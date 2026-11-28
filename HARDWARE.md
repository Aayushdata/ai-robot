# Rocky — Hardware Setup and Troubleshooting

## DSI Touchscreen

### Hardware
- Raspberry Pi 5
- 5-inch DSI touchscreen (800 × 480)
- 15-pin to 22-pin DSI display ribbon cable

### Issue
- Screen remained completely black.
- Raspberry Pi did not automatically detect the display.
- Backlight controller was missing.
- Manual driver configuration produced I2C communication errors.
- Screen fan connector measured 0V during troubleshooting.

### Root Cause
Incorrect ribbon cable orientation.

### Resolution
Corrected the ribbon cable orientation and restarted the Raspberry Pi. The display and backlight controller were subsequently detected.

### Successful Verification
- Display interface: `card1-DSI-2`
- Backlight controller: `11-0045`

### Lessons Learned
- Always shut down and disconnect power before attaching ribbon cables.
- Verify the contact orientation at both ends.
- Check physical connections before modifying software drivers.
- Never supply external power through the fan or PWM connectors.
- Do not reinstall the operating system solely because a display is not detected.

### Diagnostic Commands

```bash
ls /sys/class/drm/
ls /sys/class/backlight/
vcgencmd get_throttled
sudo dmesg | grep -Ei 'dsi|panel|backlight|touchscreen'
```

### Connection Photos
Add photographs of the correct ribbon cable orientation at both the Raspberry Pi and display ends.
