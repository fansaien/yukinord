#!/usr/bin/env python3
"""Build xcode/Yukinord.xccolortheme from Xcode's Default (Dark) theme plus the Yukinord palette."""
import pathlib, plistlib, subprocess, sys

# Base theme: argv[1] if given, else Default (Dark) from the Xcode selected by `xcode-select -p`.
if len(sys.argv) > 1:
    BASE = pathlib.Path(sys.argv[1])
else:
    dev = pathlib.Path(subprocess.run(["xcode-select", "-p"], capture_output=True, text=True, check=True).stdout.strip())
    BASE = dev.parent / "SharedFrameworks/DVTUserInterfaceKit.framework/Versions/A/Resources/FontAndColorThemes/Default (Dark).xccolortheme"
OUT = pathlib.Path(__file__).resolve().parent.parent / "xcode" / "Yukinord.xccolortheme"

# Yukinord palette (from themes/Yukinord-color-theme.json)
BG, BG_CONSOLE, LINE = "#1d2129", "#14171d", "#2e3440"
FG, MUTED, WHITE = "#d8dee9", "#616e88", "#ffffff"
FROST, BLUE = "#88c0d0", "#5e81ac"
RED, ORANGE, YELLOW, GREEN, PURPLE = "#bf616a", "#d08770", "#ebcb8b", "#a3be8c", "#b48ead"

def c(hex_, a=1.0):
    h = hex_.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return f"{r:.6f} {g:.6f} {b:.6f} {a:g}"

syntax = {
    "plain": c(FG),
    "comment": c(FG, 0.6), "comment.doc": c(FG, 0.6), "comment.doc.keyword": c(FROST),
    "keyword": c(FROST),
    "string": c(ORANGE), "character": c(YELLOW), "number": c(YELLOW), "url": c(FROST),
    "attribute": c(PURPLE), "preprocessor": c(PURPLE),
    "identifier.macro": c(PURPLE), "identifier.macro.system": c(PURPLE),
    "declaration.type": c(GREEN), "declaration.other": c(YELLOW),
    "identifier.class": c(GREEN), "identifier.class.system": c(GREEN),
    "identifier.type": c(GREEN), "identifier.type.system": c(GREEN),
    "identifier.function": c(YELLOW), "identifier.function.system": c(YELLOW),
    "identifier.constant": c(FG), "identifier.constant.system": c(FG),
    "identifier.variable": c(FG), "identifier.variable.system": c(FG),
    "mark": c(FROST), "markup.code": c(FROST), "markup.aside.kind": c(FROST),
}

with open(BASE, "rb") as f:
    t = plistlib.load(f)

t["DVTSourceTextSyntaxColors"].update({f"xcode.syntax.{k}": v for k, v in syntax.items()})
t["DVTSourceTextSyntaxFonts"]["xcode.syntax.mark"] = "SFMono-Bold - 12.0"
t.update({
    "DVTSourceTextBackground": c(BG),
    "DVTSourceTextCurrentLineHighlightColor": c(LINE),
    "DVTSourceTextSelectionColor": c(BLUE, 0.6),
    "DVTSourceTextInsertionPointColor": c(WHITE),
    "DVTSourceTextInvisiblesColor": c(MUTED),
    "DVTConsoleTextBackgroundColor": c(BG_CONSOLE),
    "DVTConsoleTextSelectionColor": c(BLUE, 0.6),
    "DVTConsoleTextInsertionPointColor": c(WHITE),
    "DVTConsoleDebuggerInputTextColor": c(FG),
    "DVTConsoleDebuggerOutputTextColor": c(FG),
    "DVTConsoleDebuggerPromptTextColor": c(FROST),
    "DVTConsoleExectuableInputTextColor": c(FG),
    "DVTConsoleExectuableOutputTextColor": c(FG),
    "DVTMarkupTextBackgroundColor": c(LINE),
    "DVTMarkupTextBorderColor": c(MUTED),
    "DVTMarkupTextNormalColor": c(FG),
    "DVTMarkupTextEmphasisColor": c(FG),
    "DVTMarkupTextStrongColor": c(FG),
    "DVTMarkupTextPrimaryHeadingColor": c(FG),
    "DVTMarkupTextSecondaryHeadingColor": c(FG),
    "DVTMarkupTextOtherHeadingColor": c(FG, 0.6),
    "DVTMarkupTextInlineCodeColor": c(FROST),
    "DVTMarkupTextLinkColor": c(FROST),
    "DVTScrollbarMarkerErrorColor": c(RED),
    "DVTScrollbarMarkerDiffConflictColor": c(RED),
    "DVTScrollbarMarkerWarningColor": c(YELLOW),
    "DVTScrollbarMarkerRuntimeIssueColor": c(PURPLE),
    "DVTScrollbarMarkerBreakpointColor": c(BLUE),
    "DVTScrollbarMarkerAnalyzerColor": c(FROST),
    "DVTScrollbarMarkerDiffColor": c(MUTED),
})

OUT.parent.mkdir(exist_ok=True)
with open(OUT, "wb") as f:
    plistlib.dump(t, f, fmt=plistlib.FMT_XML)
print(f"wrote {OUT}")
