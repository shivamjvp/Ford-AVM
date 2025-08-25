#ifndef PROXIMITY_H
#define PROXIMITY_H

void mbot_proximity_init(void);
float mbot_read_ultrasonic_front(void);
float mbot_read_ir_side(void);
void publish_proximity_data(void);

#endif