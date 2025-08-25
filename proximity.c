#include "pico/stdlib.h"
#include "hardware/adc.h"
#include <stdio.h>
#include "proximity.h"

void mbot_proximity_init(void) {
    adc_init();
    adc_gpio_init(26);  // IR sensor assumed on GPIO26 (ADC0)
}

float mbot_read_ultrasonic_front(void) {
    // TODO: Replace with real ultrasonic reading logic
    return 0.25;  // dummy test value
}

float voltage_to_distance(float voltage) {
    float a = 48.0f;
    float b = 0.09f;

    if (voltage <= 0.5f) {
        return 0.5f * voltage;
    } else {
        float distance_mm = a / (voltage - b);
        float distance_cm = distance_mm / 10.0f;
        return distance_cm;
    }
}

float mbot_read_ir_side(void) {
    adc_select_input(0);  // ADC0
    uint16_t raw = adc_read();
    float voltage = (3.3f * raw) / 4095.0f;
    return voltage_to_distance(voltage);
}

void publish_proximity_data(void) {
    float front = mbot_read_ultrasonic_front();  // meters
    float ir = mbot_read_ir_side();              // centimeters
    printf("Ultrasonic Front: %.2f m   IR Side: %.2f cm\n", front, ir);
    fflush(stdout);
}