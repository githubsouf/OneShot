
const int BUTTON_PIN = 2;
const int MOTOR_PIN1 = 6;
const int MOTOR_PIN2 = 7;

// State variables
bool buttonEnabled = false;
unsigned long enableStartTime = 0;
unsigned long enableDuration = 0;  // 0 = indefinite, >0 = timed
bool pumpRunning = false;

void setup() {
  // Initialize pins
  pinMode(BUTTON_PIN, INPUT_PULLUP);
  pinMode(MOTOR_PIN1, OUTPUT);
  pinMode(MOTOR_PIN2, OUTPUT);
  
  // Start with pump off
  digitalWrite(MOTOR_PIN1, LOW);
  digitalWrite(MOTOR_PIN2, LOW);
  
  // Initialize Serial communication
  Serial.begin(9600);
  Serial.setTimeout(100);
  
  // Wait for serial connection (optional, for PC communication)
  delay(1000);
  
  Serial.println("OneShot Pump Controller Ready");
  Serial.println("Commands: ENABLE_TIMED <seconds>, ENABLE <0|1>, PUMP_OFF");
}

void loop() {
  // Check for serial commands from PC
  checkSerialCommands();
  
  // Check if button enable has timed out
  checkButtonTimeout();
  
  // Read button state
  bool buttonPressed = digitalRead(BUTTON_PIN) == LOW;  // LOW = pressed (pullup)
  
  // Control pump based on button state and enable status
  if (buttonEnabled && buttonPressed) {
    // Button is enabled and pressed - start pump
    if (!pumpRunning) {
      startPump();
    }
  } else {
    // Button not pressed or disabled - stop pump
    if (pumpRunning) {
      stopPump();
    }
  }
  
  // Small delay to prevent excessive loop iterations
  delay(10);
}

void checkSerialCommands() {
  if (Serial.available() > 0) {
    String command = Serial.readStringUntil('\n');
    command.trim();
    command.toUpperCase();
    
    // Parse command
    if (command.startsWith("ENABLE_TIMED")) {
      // Extract duration (e.g., "ENABLE_TIMED 7")
      int spaceIndex = command.indexOf(' ');
      if (spaceIndex > 0) {
        int seconds = command.substring(spaceIndex + 1).toInt();
        enableButtonTimed(seconds);
        Serial.print("Button enabled for ");
        Serial.print(seconds);
        Serial.println(" seconds");
      }
    }
    else if (command.startsWith("ENABLE")) {
      // Extract value (e.g., "ENABLE 1" or "ENABLE 0")
      int spaceIndex = command.indexOf(' ');
      if (spaceIndex > 0) {
        int value = command.substring(spaceIndex + 1).toInt();
        if (value == 1) {
          enableButtonIndefinite();
          Serial.println("Button enabled");
        } else {
          disableButton();
          Serial.println("Button disabled");
        }
      }
    }
    else if (command == "PUMP_OFF") {
      stopPump();
      Serial.println("Pump stopped");
    }
    else if (command == "STATUS") {
      // Send status report
      Serial.print("Button enabled: ");
      Serial.println(buttonEnabled ? "YES" : "NO");
      Serial.print("Pump running: ");
      Serial.println(pumpRunning ? "YES" : "NO");
      if (enableDuration > 0) {
        unsigned long remaining = enableDuration - (millis() - enableStartTime);
        Serial.print("Time remaining: ");
        Serial.print(remaining / 1000);
        Serial.println(" seconds");
      }
    }
  }
}

void checkButtonTimeout() {
  // Check if timed enable has expired
  if (buttonEnabled && enableDuration > 0) {
    unsigned long elapsed = millis() - enableStartTime;
    if (elapsed >= enableDuration) {
      disableButton();
      Serial.println("Button enable timeout - disabled");
    }
  }
}

void enableButtonTimed(unsigned long seconds) {
  buttonEnabled = true;
  enableStartTime = millis();
  enableDuration = seconds * 1000;  // Convert to milliseconds
}

void enableButtonIndefinite() {
  buttonEnabled = true;
  enableStartTime = 0;
  enableDuration = 0;  // 0 = indefinite
}

void disableButton() {
  buttonEnabled = false;
  enableStartTime = 0;
  enableDuration = 0;
  // Also stop pump when disabling button
  stopPump();
}

void startPump() {
  // Activate H-bridge to run motor
  digitalWrite(MOTOR_PIN1, HIGH);
  digitalWrite(MOTOR_PIN2, LOW);
  pumpRunning = true;
}

void stopPump() {
  // Stop motor
  digitalWrite(MOTOR_PIN1, LOW);
  digitalWrite(MOTOR_PIN2, LOW);
  pumpRunning = false;
}
