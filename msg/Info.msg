# each motor has a unique id and specifies its target length, current position, and commanded speed.  Speed is positive if the motor is extending and negative if it is contracting.  Done is true if the motor has reached the target within the tolerance.

uint8 min_length
uint8 range
uint8 max_range
uint8 min_range
uint8 range024
uint8 range135
int8 max_speed
float64 tol
float64 low_tol
float64 p
float64 i
float64 d
float64 dist_weight
float64 ang_weight
float64 prog_weight