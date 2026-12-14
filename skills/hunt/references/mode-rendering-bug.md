# Rendering Bug Mode

Activate for "PDF looks wrong", page break issues, fonts not rendering, or broken PDF output.

## Diagnosis checklist

- **WeasyPrint bugs**: `rgba()` causes the double-rectangle bug (use solid hex); `page-break-inside: avoid` is ignored (use explicit breaks).
- **Font loading**: check `@font-face` paths, CORS headers, and file format support.
- **Page overflow**: calculate content height against page height; suggest line-height or padding reduction.
- **Browser print CSS**: confirm `@media print` rules, `@page` margins, and orphan/widow control.

Static analysis first (CSS review), then reproduce if needed.
