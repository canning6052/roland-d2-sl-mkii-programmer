# Hardware testing

Automated validation catches structural mistakes, but the physical SL MkII and
Roland D2 are the final authority.

## Promotion workflow

1. Verify the official Roland address, range and encoding.
2. Clone a hardware-proven template.
3. Write the experiment to Template 31.
4. Validate the exact binary changes.
5. Test the smallest meaningful behavior on real hardware.
6. Record the result.
7. Promote only after success.

## Template 31 Continue experiment

File:

`templates/experiments/slot31/D2seq_Continue_slot31_test.syx`

The file is binary-validated but intentionally not part of the v1.1.0
production installer.

Test procedure:

1. Write the file to Template 31 with Edisyn.
2. Set the D2 Sync Mode to REMOTE.
3. Start a pattern with the SL Play button.
4. Stop midway through the pattern.
5. Press the SL Fast-forward button, labelled `Continue`.

Expected result: playback resumes from the stopped position rather than
starting from the beginning.

Report the D2 firmware version if known, the SL MkII model, what happened, and
whether repeated tests behaved consistently.
