# Open decisions

The end-of-run feedback instruction names both series scripts, while the checkpoint rule limits checkpoint creation to 45-minute intervals. The run is finishing before its first interval. The final call checks the interval and saves the final archive without an early checkpoint.
