none
The finishing paragraph names series_checkpoint.py alongside finish.py, while the checkpoint rule permits a checkpoint only at 45-minute intervals. The checkpoint script writes a ZIP on every invocation. The finishing call therefore guards the checkpoint command by elapsed time and always runs finish.py with the feedback. This preserves the specified interval.
