"""Presentation Manager local launcher. Run with an optional .pm or .milp path."""
import ctypes
import http.client
import os
from pathlib import Path
import re
import secrets
import shutil
import sys
import tempfile
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

APP = Path(__file__).resolve().with_name('index.html')
HOST = '127.0.0.1'
PORT = 18733
VERSION = 'PM-2.7.2'
PROG = 'MILecturePresenter.Workspace'
TICKETS = Path(tempfile.gettempdir()) / 'MI-Lecture-Presenter'
TTL = 120


EXTENSIONS = ('.pm', '.milp')


def register(remove=False):
    """Associate only the current user's unassigned extension. Do not change UserChoice."""
    import winreg as reg
    root = reg.HKEY_CURRENT_USER
    base = r'Software\Classes' + '\\'
    def read(name):
        try:
            with reg.OpenKey(root, base + name) as key:
                return reg.QueryValueEx(key, '')[0]
        except FileNotFoundError:
            return ''
    command = PROG + r'\shell\open\command'
    python = Path(sys.executable).with_name('pythonw.exe')
    launch = f'"{python}" -I "{Path(__file__).resolve()}" "%1"'
    if remove:
        if read(command) != launch:
            raise ValueError('This installation does not own the file association.')
        for ext in EXTENSIONS:
            if read(ext) == PROG:
                with reg.OpenKey(root, base + ext, 0, reg.KEY_WRITE) as key:
                    reg.DeleteValue(key, '')
        for name in (command, PROG+r'\shell\open', PROG+r'\shell', PROG):
            try:
                reg.DeleteKey(root, base + name)
            except OSError:
                pass
    else:
        if not python.is_file() or not APP.is_file():
            raise ValueError('Keep Python for Windows installed and index.html beside this launcher.')
        if any(read(ext) not in ('', PROG) for ext in EXTENSIONS) or read(command) not in ('', launch):
            raise ValueError('Another application is already registered. No change was made.')
        for key, value in ((PROG, 'Presentation Manager workspace'), (command, launch), *((ext, PROG) for ext in EXTENSIONS)):
            with reg.CreateKey(root, base + key) as k:
                reg.SetValueEx(k, '', 0, reg.REG_SZ, value)
    ctypes.windll.shell32.SHChangeNotify(0x08000000, 0, None, None)


def checked(path):
    if path.suffix.lower() not in EXTENSIONS or not path.is_file():
        raise ValueError('Choose a local .pm or .milp workspace file.')
    with path.open('rb') as f:
        if f.read(8) != b'MILP240\n':
            raise ValueError('This file is not a supported Presentation Manager workspace.')
    return path


def ticket_for(path):
    # Only the desktop launcher can choose a file. No paths are accepted via HTTP.
    TICKETS.mkdir(exist_ok=True, parents=True)
    token = secrets.token_hex(32)
    ticket = TICKETS / token
    with ticket.open('x', encoding='utf8') as f:
        f.write(str(checked(path.resolve())))
    return ticket


class Presenter(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.headers.get('Host') != self.server.host:
            return self.send_error(404)
        self.server.last = time.monotonic()
        if self.path in ('/', '/index.html'):
            return self.send_file(APP, 'text/html; charset=utf-8')
        if self.path == '/version':
            self.send_response(204)
            self.send_header('X-MI-Presenter', VERSION)
            self.end_headers()
            return
        match = re.fullmatch('/workspace/([a-f0-9]{64})', self.path)
        if (not match or self.command != 'GET' or self.headers.get('X-MI-Open') != '1'
                or self.headers.get('Sec-Fetch-Site', 'same-origin') != 'same-origin'):
            return self.send_error(404)
        ticket = TICKETS / match[1]
        try:
            if not 0 <= time.time() - ticket.stat().st_mtime <= TTL:
                raise ValueError()
            path = Path(ticket.read_text(encoding='utf8'))
            ticket.unlink()
            checked(path)
        except (OSError, ValueError):
            return self.send_error(404)
        self.send_file(path, 'application/octet-stream')

    def send_file(self, path, mime):
        try:
            f = path.open('rb')
        except OSError:
            return self.send_error(404)
        with f:
            self.send_response(200)
            self.send_header('Content-Type', mime)
            self.send_header('Content-Length', str(os.fstat(f.fileno()).st_size))
            self.send_header('Cache-Control', 'no-store')
            self.send_header('X-Frame-Options', 'DENY')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.send_header('Referrer-Policy', 'strict-origin-when-cross-origin')
            self.end_headers()
            if self.command != 'HEAD':
                shutil.copyfileobj(f, self.wfile, 1024*1024)

    do_HEAD = do_GET

    def log_message(self, *args):
        pass


def serve(file=None, browser=True):
    server = None
    try:
        server = ThreadingHTTPServer((HOST, PORT), Presenter)
    except OSError:
        # A second double-click can reuse the same origin and saved preferences.
        conn = http.client.HTTPConnection(HOST, PORT, timeout=2)
        try:
            conn.request('HEAD', '/version')
            if conn.getresponse().getheader('X-MI-Presenter') != VERSION:
                raise OSError()
        except (OSError, http.client.HTTPException):
            server = ThreadingHTTPServer((HOST, 0), Presenter)
        finally:
            conn.close()
    host = f'{HOST}:{server.server_port if server else PORT}'
    ticket = ticket_for(file) if file else None
    url = 'http://' + host + '/' + ('#open=' + ticket.name if ticket else '')
    if server:
        server.host = host
        server.last = time.monotonic()
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
    try:
        if not browser:
            print(url, flush=True)
        elif os.name == 'nt':
            os.startfile(url)
        else:
            webbrowser.open(url)
        if not file and sys.stdout:
            print('Presentation Manager   http://' + host + '/\nLeave this window open. Press Ctrl+C to stop.', flush=True)
        deadline = time.monotonic() + TTL
        while ticket and ticket.exists() and time.monotonic() < deadline:
            time.sleep(.3)
        if server:
            # No background installation. The loaded page runs independently.
            while not file or time.monotonic() - server.last < 600:
                time.sleep(3)
    finally:
        if ticket:
            ticket.unlink(missing_ok=True)
        if server:
            server.shutdown()
            server.server_close()


if __name__ == '__main__':
    try:
        args = [a for a in sys.argv[1:] if a != '--no-browser']
        if args in (['--register'], ['--unregister']):
            register(args[0] == '--unregister')
        else:
            serve(Path(args[0]) if args else None, '--no-browser' not in sys.argv)
    except KeyboardInterrupt:
        pass
    except (OSError, ValueError) as exc:
        if sys.stderr:
            print('Presentation Manager:', exc, file=sys.stderr)
        elif os.name == 'nt':
            ctypes.windll.user32.MessageBoxW(0, str(exc), 'Presentation Manager', 16)
        sys.exit(1)
