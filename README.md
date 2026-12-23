# Presentation Manager (PM)

[Open Presentation Manager](https://mazhar17.github.io/pm) · v2.7.2

A mouse-first classroom presenter for PDFs, documents, spreadsheets, slides, images, videos, webpages and YouTube by Prof. Mazharul Islam. Double-click **index.html** in a recent desktop Chrome or Edge browser. The file works offline with no installation, build step or sign-in.

## Open a saved lecture from Windows

Older **.milp** workspaces still open. Save one again to create a **.pm** copy. The original stays unchanged.

Double-click a trusted **.pm** file in File Explorer. The presenter opens the saved starting tab directly in your default browser. A new page opens for each file so an existing class is not replaced. Your source file is unchanged. Save a new workspace to keep edits. For unfamiliar files, first review the contents using **Open workspace** in the app. Saved online resources can contact their sites when displayed.

The Windows launcher uses your local Python installation, serves the presenter on 127.0.0.1 and transfers only the selected workspace using a one-time link. Double-click the file again if you refresh the page. The automatic server stops after ten idle minutes. A manually started **Start Presenter.py** server stays open until stopped. Browser settings and local sessions can differ between the launcher, a directly opened HTML file and a hosted site.

On a new Windows machine with Python 3.10+ and pythonw.exe installed, keep the two app files together and run `python -I "Start Presenter.py" --register` once from the app folder. Use `python -I "Start Presenter.py" --unregister` before moving or removing the folder. This changes the current user's association only. If Windows has an existing default, use Default apps to select the registered handler.

## Settings and private notes

Choose **Settings** on the home screen or the sliders beside **Presenter view**. Change the default lecture length, first and final warnings, note text size, preview visibility and mouse controls. Changes save in the current browser. The warning times are minutes remaining. Set either to 0 to turn it off. The first warning must be earlier than the final warning when both are enabled. A saved workspace supplies its own duration. Changing a default never restarts a running or paused timer.

**Private notes** appear above **Open projector**. Select text and use bold, italic, underline, highlight, bullets, numbering or clear formatting. Ctrl+B, Ctrl+I and Ctrl+U also work. Paste brings in plain text. Use the expand button for more writing space. Formatting stays with the slide in local sessions, JSON backups and workspaces. Use v2.7 or later to reopen formatted notes. Share the annotated PDF with students instead of the workspace. On a duplicated display everyone can see your notes.

## Switch worksheets

Open **Add resource → Sheet** and choose the original XLSX or ODS file. The worksheet bar appears above the page even with one workbook open. The active sheet is green. Click a name to jump to its first page. Click the sheet count to see all names and page ranges or scroll across the tabs with the mouse wheel. In full screen, move the pointer to the top edge to reveal the controls.

The lower counter numbers pages across the whole workbook. **Sheet page** shows the position within the selected sheet on larger screens. The highlighted tab follows page changes. Hidden sheets stay out of the list. A visible sheet with no readable values gets a placeholder page. CSV and TSV contain one table and have no sheet bar.

Save a new **workspace** to retain worksheet navigation. Older workspaces only contain flattened pages. Use **Open workbook** to add the original spreadsheet again. An identical preview can reuse the existing tab. If the output has changed, the new copy opens separately. Keep the older copy for its notes and annotations.

## Presenter view

Open **Presenter view** or press **D**. On Windows, use **Win + P → Extend** and open the separate projector. The large **Up next** preview is clickable. It shows the following page of the current resource. Use **Playlist** to preview a different resource.

Set the lecture length from 1 to 240 minutes and click **Start**. The countdown stays visible when you expand notes. The following defaults are adjustable in Settings. Use Extend and a separate projector window to keep them private.

| Remaining | Instructor sees |
| --- | --- |
| More than 5 minutes | A large countdown and progress bar |
| 5:00 through 2:01 | Amber with a five-minute warning |
| 2:00 through 0:01 | Red with a two-minute warning |
| 0:00 and beyond | Time is up, then a plus sign and overtime |

A short timer starts in its applicable warning range. **Pause** freezes the time and alert. **Resume** continues. The circular arrow resets both. Activity timers in BOPPPS stay independent.

## Open documents, spreadsheets and presentations

Use **Add resource** or drop files from Explorer. Use **Choose multiple local file types** to mix materials. Prepare your tabs before connecting the projector, since the first valid file in a new group becomes active.

| Choose | Formats | Static preview |
| --- | --- | --- |
| Document | DOCX, ODT, TXT, MD | Reflowed text, headings and common embedded images. Markdown has basic heading support. |
| Sheet | XLSX, ODS, CSV, TSV | Tables on several pages if needed. Up to seven columns per page. Excel uses saved values. Recalculate and save in Excel first if a cell shows “No saved value”. |
| Slides | PPTX, PPSX, ODP | One page per visible slide, with basic text and images. ODP uses a simplified layout. |

The browser builds a local, image-based PDF for each file. Use navigation, ink, notes, the lecture playlist, the projector and annotated PDF export as usual. Save a **workspace** to keep those exact pages with your annotations. The original editable document stays on disk and is not embedded in the workspace. Reopening a changed source may create a different session.

**Review before class.** Fonts, layouts, tables, dates and numeric formats may change. Charts, diagrams, mathematical notation, hidden content, comments and tracked changes may render differently or be omitted. Use a clean teaching copy without confidential material. Macros, formulas, animations and embedded media do not run. For exact formatting, older DOC/XLS/PPT files, protected files or a failed import, export a PDF from your original application and add that PDF.

For direct imports use recent desktop Chrome or Edge. Use UTF-8 for text. Large files may exceed browser limits. The preview accepts at most 48 MiB per source, 120 generated pages and 256 columns per sheet, with additional limits on decompressed content and long cells.

## Browse YouTube during class

Choose **Add resource → Webpage**, enter https://www.youtube.com/ and choose **Add tab**. The presenter keeps this address as a browser link. You can also save YouTube channels, search results and playlist pages. Use **Open YouTube** or type a search and click **Search**. Browsing opens in a separate browser tab and the projector remains dark while the YouTube link tab is active. Move the browser window to the second display yourself if you want to show it there.

To show a specific video, copy its link and choose **Add a video link**. Launch the presenter with **Start Presenter.py** or use a hosted copy for embedded playback. A direct video URL selects the YouTube player automatically. Save a new workspace to retain these tabs.

## Arrange and preview your lecture

1. Load your materials. Click **Playlist** in the tab strip or press **Q**. For a single PDF, open an additional resource or use Q. On compact screens, use the list icon.
2. The next tab is selected initially. Click any item to preview it. Use **Move up** and **Move down** to change tab order. These changes take effect immediately. Save the workspace to keep the order for your next class.
3. Choose a PDF page, inspect markings, or seek through a muted local video. A document preview shows the full page or its active whiteboard. **Load preview** contacts the online provider only when requested. Website interactions do not transfer to the live view. Online audio may be audible through classroom speakers.
4. Select **Show selected** to switch to your choice. A local clip opens paused at the chosen time. The **Next** arrow beside Playlist goes directly to the next resource in order. The slide arrows still advance within a PDF. Browser-only links can be opened separately while staying in the playlist.
5. For private preview, press **Win + P**, choose **Extend**, and use Presenter view with a separate projector window. If sharing online, share only that window. A duplicated display reveals everything on the computer screen. Previewing leaves the current resource live, including any ongoing playback. Blanking stays in effect until you select Show.

## Save a class for later

1. Open your materials and arrange the tabs. Set the PDF pages, prepare diagrams, pause videos at useful moments and set any repeat ranges. Complete any active BOPPPS activity before saving.
2. Click **Workspace** in the top bar. On narrow screens and in full screen, use the folder icon. Name the lecture, for example **ME4011 Lecture 04**, and choose which tab should appear first. Check the estimated size and click **Save workspace**.
3. Look in Downloads for the **.pm** file. It contains the local materials, including entire video files. Keep enough free disk space and allow the download to finish. Test the file before leaving the original computer. You can copy it to another computer that has Presentation Manager v2.4 or later.
4. On the home screen choose **Open workspace**, or drop one .pm file into the app. During a lecture choose **Workspace → Open workspace**. Review the list and select **Restore workspace**. This replaces the current tabs and stops any projection. Use a workspace you trust. Online tabs contact their providers when opened.
5. Reconnect the projector when ready. Videos open paused. The timer starts with the saved duration and waits for you to press Start. Changes do not update the downloaded copy automatically. Use Save workspace again for a new copy.

**Instructor copy.** A workspace is unencrypted. It includes the original local files, active document sessions, annotations, private notes, whiteboards, BOPPPS plans, saved frames and online addresses. A document you added without visiting can include its last locally saved session. Never put a private workspace in a public repository. Use Export PDF to share an annotated handout.

- **PDFs and images** retain page, pan, zoom, rotation, calibration, drawings and active whiteboard. Restored tabs use independent session copies so existing saved sessions remain available. Undo history and other named sessions are excluded. Password-protected PDFs may prompt again.
- **Videos** retain playback position, speed, volume, mute and A–B marks. A saved still retains its connection to the clip when both tabs are included.
- **Webpages and YouTube** retain the URL and label, with segment times, repeat setting, supported speed and last known playback position for YouTube. Launch with **Start Presenter.py** for embedded playback. Internet access is required. Page contents, form entries, logins and streamed video are excluded.
- **Presentation state** such as an active spotlight, open projector window or running timer is temporary. Switching displays can change the exact pan offset. Browser storage and file size limits depend on the computer.

## Start a class with online resources

For a class that includes YouTube, double-click **Start Presenter.py** in the project folder. Python 3 opens the presenter at http://127.0.0.1:18733/ on this computer. Keep the console open during class, then press Ctrl+C there to stop. If Python files open in an editor, run **py "Start Presenter.py"** in that folder. The launcher serves only the app. A hosted HTTPS copy also supports the player. Opening index.html directly still supports local files and compatible webpages, with external playback for YouTube.

The launcher, direct file and hosted copy use separate browser storage. To move a saved session, export its JSON from Data & Backup and restore it with the same PDF or image in the new window. Use one launch method consistently.

1. Choose **Add resource** or **+**. Select PDF, Image or Video, or choose several local file types together. Ctrl+O also opens a mixed file picker.
2. For a **Webpage**, paste its public HTTPS address. Give it a short name and choose **Add tab**. Use **Edit** to change the address or name. **Reload** starts over. Use **Open externally** for a blocked site, sign-in, or a page needing browser storage. A browser may leave a blocked frame blank.
3. For **YouTube**, paste a video link. You can enter a start and end in seconds or minutes and seconds. For example, start at 1:10 and end at 1:35, choose **Repeat**, then press **Play**. The player offers supported speeds. Restart returns to your chosen start. Timing and resumption are approximate. YouTube restrictions, ads and connection quality may affect playback. Capture, annotation and precise stepping are for local media.
4. On two displays use **Extend**, then open and position the projector window before selecting an online tab. The live site or video moves to that display. Use F11 in the projector window for a full-screen webpage. Interact with the site there and control YouTube from the laptop. If prompted, click Play on the player. Use the presenter buttons when keyboard focus is inside a webpage. External windows must be moved to the desired display manually.
5. Switching tabs, changing displays or blanking unloads the live page to stop background audio. Webpage interactions can be lost. YouTube keeps its last known position while the app stays open. Workspace files retain online links. Individual document backups exclude them.

Use only trusted links suitable for projection. Online services receive requests when you open them. Check the materials before class and keep local alternatives for unreliable connections.

## First lecture
1. Select **Try demo** for a three-page ME4011 load-curve exercise. Select **Add resource** or drag your own files onto the window.
2. For a single screen, press **F**. For two displays, follow the presenter instructions below. Move to the bottom edge for controls. Click the expand icon or press Esc to leave full screen.
3. In Navigate mode, left-click the slide to advance and right-click to go back. The scroll wheel works with any tool. Use the number box to jump to a slide.
4. Select Pen or Highlighter, then drag. Click the colour dot to set colour and width. Hold Shift while drawing a straight line. The eraser removes whole strokes. Right-click with a tool to return to Navigate.
5. Reopen the same PDF to continue in the latest saved session. Choose **Sessions** to name your first class, or create a new session for another section.
6. Choose **Export PDF** to share your handout. Keep a separate JSON backup for editable notes.

## Prepare a class with several files

1. Choose **Add resource** and **Choose multiple local file types**. Hold Ctrl to select a mix of local resources together, or drop files from Explorer. Use **Add resource** or **+** to add another group. The first valid file in each group becomes active, so add materials before projecting.
2. Drag the tabs into teaching order. Click each tab to check it. For example, open the lecture PDF at slide 8, rotate a turbine diagram, and seek to the start of a demonstration clip. Click the PDF tab to begin.
3. Click a tab to switch. Scroll over the strip to reach more files. In full screen, move to the top edge to reveal the strip. The projector follows the active tab and keeps the file names, private notes and controls off the audience display. The lecture timer continues across files.
4. Use the video controls to play, seek and adjust volume. Set speed with the **1×** menu. Clips pause when you switch away. Click Play when you return. Sound comes from the computer's selected audio output. Blank hides the picture only. Pause the video to stop audio.
5. Click **×** to close one tab or the back arrow to end the class. Save a workspace before closing to keep the tab list, zoom and video positions. Reopen each original PDF or image to recover its saved sessions. Export and JSON backups apply to the active document only.

Images open as one-page documents with drawing, zoom, pan, rotation, notes and PDF export. PNG, JPEG, WebP, BMP, GIF and AVIF depend on browser decoding. Animated images use a still frame. Images are fitted to a maximum of 4096 pixels per side against white. Calibrate a known distance for measurements, including after rotation. Identical PDFs or images reuse one tab. Video support depends on the browser and installed codecs. Try MP4 or WebM and check playback and sound before class. Large sets of files use more memory. Close unused tabs as needed.


## Teach with a video clip

**Repeat a short demonstration**

1. Start a clip, or scrub the player to the beginning of the section. The −0.1 s and +0.1 s buttons pause and move in tenths of a second.
2. Click **A** at the start. Move forward at least 0.25 seconds and click **B**. The player returns to A and enables **Loop**. If paused, click Play.
3. Click **Loop** to stop or restart repetition while keeping the marks. The × beside Loop clears both marks. Setting a new A also clears B. Each open clip keeps its own marks until you close it. Seek timing depends on the browser and video encoding.

**Save or draw on a frame**

- **Capture PNG** pauses the clip and downloads a clean still with the video name and playback time. It excludes player controls and private notes.
- **Annotate** pauses the clip and opens the still beside it as an image tab with the pen selected. Use the pen, highlighter, drawing tools, zoom or labels. The projector shows this frame and its marks. Identical images can reuse an existing tab and its saved annotations.
- Choose **Save PNG** on the frame tab for the complete image with marks, including areas outside the current zoom. **Export PDF** is also available. Use **Back to video**, then Play to continue. The annotated tab stays open. The source video is unchanged.
- To resume editing in a later class, save a clean PNG from the video and export JSON from its matching frame tab. Open the clean PNG and restore the JSON. A marked PNG is a flattened copy. It cannot be used to restore editable strokes.
- In full screen, move the mouse to the top edge to reveal the controls. Use the app's full-screen button or F to keep access to the class tabs.

## Teaching tools

Open a slide or board and click **Tools** (K). The crossed ruler and pencil icon on the bottom toolbar also opens the toolbox in full screen. Select **Done** when you finish drawing.

- **Draw:** Drag lines, arrows, rectangles or ellipses. Hold Shift for 45° increments, squares or circles. For XY axes drag from the origin toward the opposite corner. Toggle the grid on a whiteboard (W) for graph paper. Undo removes the latest drawing operation.
- **Ruler:** Drag between two points. Default distances are millimetres on the PDF page or grid squares on a board. For a scaled diagram, choose Calibrate and drag a known reference. Enter its actual length and unit, such as 5 m. The ruler then uses that scale for this slide or board until the file closes. Use RESET during calibration to clear it. A single scale assumes a uniformly scaled drawing. It is unsuitable for perspective views or graphs with differing axis scales.
- **Protractor:** Click the vertex, then one point on each ray. The smaller included angle appears in degrees. Press V to cancel an unfinished measurement.
- **Equation or text:** Type a short expression, select symbols from the palette and click Place label. Click once where the label should appear. Use x^2, T_1 or x^{−1} for numeric superscripts and subscripts. Labels use Unicode, without full LaTeX typesetting. Erase and replace a label to change it.
- **Calculator:** Use the keypad or type an expression. Use explicit multiplication as in 2*pi*50. Supports parentheses, powers (^), trig in DEG or RAD, inverse trig (asin, acos, atan), square root, exp, ln, log base 10, abs, pi, e and Ans. Press Enter or =, then Place result and click on the page.
- **Units:** Choose from twelve quantities, enter a value and choose the source and target units. Use the swap button to reverse the units. Temperature conversions are for absolute temperatures. Choose Place result to annotate the slide.

## BOPPPS class plan

Press **J** to open the six stages. Enter one prompt per stage and assign minutes. Set zero minutes to hide the activity timer. The built-in 50-minute load-curve example is optional. Loading the example replaces the current plan after confirmation if prompts already exist.

1. **Bridge-in** — Connect the topic to an everyday experience.
2. **Objectives** — Show measurable learning outcomes.
3. **Pre-assessment** — Pose a diagnostic question and take a show of hands.
4. **Participatory learning** — Set a pair or group task.
5. **Post-assessment** — Ask a new question to check learning.
6. **Summary** — Collect takeaways or an exit response.

**Show to class** sends the selected card to the projector and shows it on the instructor screen. The editor stays on the laptop in extended mode. Use Start timer, Pause, Resume or Reset. The activity clock is separate from the lecture timer. Edit plan or Back to slides ends the current activity. Answers are discussed in class. There is no student response collection. Stage prompts and durations are stored with the session and exported in private JSON backups. They are omitted from PDF handouts.

## Presenter view for two displays

1. Before showing private notes on Windows, press **Win + P** and select **Extend**. A duplicated display or sharing your whole desktop can expose instructor notes.
2. Open a PDF. Click **Presenter view** or press **D**. The right panel stays on the instructor display. If using an online meeting, share only the projector window.
3. Click **Open projector**. If prompted, allow pop-ups for this app. Move the new window to the second display and double-click it to enter full screen. Return to the instructor window to teach. The projector receives the current slide, ink, laser, spotlight, magnifier, curtain and whiteboard. It does not receive the presenter controls, notes, timer or preview.
4. Click **Blank** or press **B** to turn the audience view black while keeping the instructor view visible. Change slides if needed. Click **Show slide** or press **B** again when ready. Use **Stop** to close the projector without closing the instructor panel.
5. Click the thumbnail under **Up next** to advance. The preview shows the next PDF slide including its existing ink. On the last slide the thumbnail is replaced by an end message.
6. Type reminders in **Private notes**. Each slide has its own notes in each session. Click the expand icon beside the slide number to make more room, then click it again to restore the preview. The timer stays visible. Press Escape to leave the text field and use slide shortcuts.
7. The countdown defaults to 50 minutes. Enter 1–240 minutes, then click **Start**. Pause, resume or reset as needed. The timer shows overtime with a plus sign. It runs while the panel is hidden and across session switches. Closing the lecture resets it. Restoring a workspace sets the saved duration with a fresh countdown.

**Privacy:** The editable JSON backup includes your class plan and private notes in plain text. Keep it private. Share the annotated PDF with students. Private notes entered in this app are excluded from handouts. Nothing removes confidential material already in your source PDF.

## Lecture sessions

- **Sessions** (Ctrl+S) is the folder icon beside the file name. After renaming a session, its name appears on the button. Exit full screen with F to use the header buttons.
- Rename **Main lecture** to a class name such as Section A. Choose **New session** for a clean start at slide 1, or **Duplicate** to keep a separate copy of the current drawings and position.
- Select **Resume** beside another session to switch. **Delete** removes the active session after confirmation. Data & Backup → Reset clears the active ink and private notes and resets tool preferences. Other sessions are preserved.
- Your slide number, private notes, class plan, slide ink and whiteboard ink save automatically after edits and navigation in supported browsers. Green indicates local saving is available, amber means a save is pending and red signals a problem. Finish saving before closing. Use a JSON backup if storage fails. If another tab updates your session, duplicate your work instead of overwriting it.
- To transfer a lecture, copy the original PDF and **Data & Backup → Export JSON** together. Open the same PDF in the other browser, choose a fresh session and restore the JSON. This replaces the active session’s ink, notes and drawing preferences. Older backups without notes preserve the current notes. JSON does not include the original PDF, all sessions or the saved slide position. Use a separate backup for each section.

## Export a handout

Choose **Export PDF** (Ctrl+Shift+S), select whether to include marked boards, review the page count and file name, then click **Download PDF**. Drawings are added as vector paths. Typed and measured labels are embedded as high-resolution images. The app inserts a plain white page after each slide with board notes when requested. Empty boards, grid lines and temporary presentation tools are excluded. Text already selectable in the source remains selectable. Use the original PDF with JSON for future editing.

Review the exported file before sharing. The original pages remain in the copy, including content behind the curtain or covered with ink. Export does not redact content or sanitize source PDFs. Use trusted, unprotected lecture files. Export can fail on encrypted or malformed PDFs. Altering a signed PDF may invalidate its signatures.

## Classroom tools

With a PDF or demo open, use the four icons next to the drawing tools. Their keyboard shortcuts also work with the toolbar hidden.

| Key | Tool | Mouse controls |
| --- | --- | --- |
| S | Spotlight | Move to illuminate an area. Scroll to resize the circle. |
| M | Magnifier | Inspect the slide and its ink. Scroll between 1.5× and 5×. |
| C | Screen curtain | Drag the blue handle or scroll down to reveal the slide. Annotate the exposed part. Press C again to uncover the slide. |
| W | Whiteboard | Use the blank board linked to this slide. Toggle the grid, sketch with the pen and click Back to slide. |

Click once to freeze the spotlight or magnifier. Click again to resume tracking, or right-click to dismiss it. The wheel adjusts the active tool while an overlay is open. Use the arrows to change slides. The curtain, spotlight and magnifier close on a page change and are not part of the saved notes.

Each slide has independent board ink and slide ink. Switching pages closes the board but keeps the strokes. Reopen the board on the same slide to continue. Slide and board ink have separate undo histories. Press W to return to the original slide. A JSON backup includes both sets of strokes. Backups from v1.0.0 through v1.3.0 can be restored on the same PDF.

## Shortcuts
| Key | Action |
| --- | --- |
| Q | Open the lecture playlist and preview |
| K / J | Teaching tools / BOPPPS class plan |
| D / B | Open or close presenter view / blank or show the projector |
| F / T | Toggle full screen / toolbar in full screen |
| V / L | Navigate / laser pointer |
| P / H / E | Pen / highlighter / stroke eraser |
| Left or right arrow, Page Up or Page Down | Previous or next slide |
| Home / End | First or last slide |
| Ctrl+Z / Ctrl+Y | Undo / redo on the current slide |
| + / - / 0 | Zoom in / out / fit. In Navigate, drag to pan and double-click to fit when zoomed. |
| Alt+1–9 | Select a file by position |
| Alt+Left / Right | Switch files. Add Shift to reorder. |
| [ / ] / R on video | Set loop start / set end / toggle repeat |
| Comma / period on video | Pause and move back / forward 0.1 s |
| I on video | Pause and annotate the frame |
| Space / Left or Right on video | Play or pause / seek 5 seconds. Add Shift to seek 10 seconds. |
| Ctrl+O / Ctrl+P | Add files / print the current slide with annotations |
| ? | Quick guide |

## Data and limitations
All PDF rendering and drawing happen in the browser. Local materials work offline. Online tabs contact their providers. Adding YouTube loads the official player API. Preferences are stored locally where supported. Sessions are stored in IndexedDB in the browser profile, keyed to the PDF content. Identical copies share sessions. Changed PDFs, other browsers, private windows and a published site can have separate storage. Clearing browser data can delete notes. On shared computers, protect your profile and remove private sessions before leaving. The original PDF is unchanged. The backup is not a PDF and does not contain your PDF pages. CSV exports slide numbers with separate counts for PDF and whiteboard strokes. Only restore your own backups. Interactive PDF forms and embedded video are outside this release. Large or complex slides may take longer to render from disk.

## Release notes
2.7.2 — New workspaces use .pm. File selection, drag and drop and the Windows launcher also accept legacy .milp workspaces.

2.7.1 — Renamed the app Presentation Manager (PM), added the PM favicon and updated the license links. Existing .milp files remain compatible.

2.7.0 — Added direct Windows workspace opening, configurable timer warnings and formatted private notes above the projector controls.

2.6.1 — Added worksheet tabs and a page-range menu for XLSX and ODS workbooks. Saved workspaces retain sheet navigation.

2.6.0 — Enlarged Up next and added private timer warnings at 5 and 2 minutes. Added offline static previews for 11 document, spreadsheet and presentation formats.

2.5.0 — Added the lecture playlist, instructor preview, one-click resource advance and YouTube browser links. Earlier workspaces and document backups remain readable.

2.4.0 — Added portable .milp workspace files with embedded local materials, saved tab order and positions, a selectable opening tab and a restore preview.

2.3.0 — Added the resource picker, web and YouTube tabs, timed YouTube segments, repeat, projector controls and an optional local launcher.

2.2.0 — Added per-video A–B repeat, fine seeking, PNG capture and editable frame tabs with annotated PNG export and a return button.

2.1.0 — Added multi-file selection, draggable tabs, image annotation and rotation, plus video playback with projector support.

2.0.0 — Added engineering drawing and measurement, Unicode labels, calculator, unit conversion and session-specific BOPPPS prompts with an activity timer.

1.3.0 — Added a separate projector window, per-slide private notes, next-slide preview, countdown and projector blanking. JSON backups now include private notes.

1.2.0 — Added local autosave, named sessions, resume on reopen, editable backup compatibility and PDF export with optional interleaved whiteboards.

1.1.0 — Added spotlight, magnifier, adjustable curtain, per-slide whiteboards with a grid, and backward-compatible import of v1.0.0 ink.

1.0.0 — First release with local PDF opening, auto-fit slides, mouse and keyboard controls, a floating full-screen toolbar, adjustable pen and highlighter, red laser, eraser, undo/redo, zoom, session backup and a classroom demo.

## Online and offline use

Open [Presentation Manager](https://mazhar17.github.io/pm) online, or download index.html for offline use. Keep Start Presenter.py beside index.html for Windows file opening and local YouTube support. Save a workspace before switching between the desktop launcher, offline file and hosted site. Each address has separate browser storage.

[Presentation Manager](https://mazhar17.github.io/pm) ©2026 [Prof. Mazharul Islam](https://mazhar17.github.io/MI) · Distributed under the [Creative Commons Attribution (CC BY) 4.0 International License](https://creativecommons.org/licenses/by/4.0/)

Bundled Mozilla PDF.js 5.6.205 uses the Apache License 2.0. PDF export uses pdf-lib 1.17.1 (MIT, Andrew Dillon). The renderer, writer, font, CMap and image library license texts are embedded in the licenses section of index.html. Those components retain their own terms.
