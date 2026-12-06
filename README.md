# Image Size Limit Lab

Replay recorded JPEG and PNG encoder trials against an exact byte ceiling. The sample CSV contains the baseline trials for three synthetic images. Use the checker to identify the first recorded attempt that fits a limit, or to compare another ordered trace.

## Run

```sh
python tools/check_size_trials.py --limit 100000
python tools/check_size_trials.py --limit 50000
```

The first command finds a 91,252-byte candidate at quality 0.35 for `detailed-q98.jpg` and an 80,472-byte candidate at quality 0.05 for `large-noise.jpg`. The PNG candidate is over budget. The second command finds no qualifying candidate in these recorded trials. The CSV stops when the original experiment found an acceptable result, so shorter traces cannot rule out a smaller result from settings that were never tried.

## Bring a trace

Pass a CSV path as the first argument. The schema is `scenario,file,quality,bytes`. Use one row per attempted encode, in attempt order within each scenario and file. Use a blank quality for an encoding step with no quality control. The checker reads recorded bytes and reports the first qualifying row in each group.

Read the [reproduction checklist](CHECKLIST.md) before comparing outputs. The synthetic inputs, complete trace and browser workflow are linked from the [PixShrinks 100 KB experiment](https://pixshrinks.com/compress-image-to-100kb).
