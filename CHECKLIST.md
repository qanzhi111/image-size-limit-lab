# Reproducing an image byte-limit check

1. Save the original input locally. Record its dimensions, exact file length and SHA-256.
2. Record the browser or encoder version, format, quality grid and whether the dimensions are held fixed.
3. Count saved bytes as integers. Record the exact limit in bytes before comparing any results.
4. Capture the attempts in order. Preserve failed decodes and any attempted output above the ceiling. Mark any omitted settings when the encoder stops at the first success.
5. Reopen the selected download. Confirm that it decodes, that dimensions match the intended output and that the saved file still meets the ceiling.
6. When a valid input already fits the ceiling and the tool offers the original, compare the input and download hashes.
7. Inspect the image at the intended viewing size. A file-size pass establishes the byte count. Assess legibility or visual quality separately.
