/*
 * OneShot Sunscreen Dispenser - Arduino Control with Load Cell
 * 
 * Integrates PC control with existing load cell functionality
 * 
 * Hardware:
 * - Pin 2: Push button (INPUT_PULLUP)
 * - Pin 6: H-bridge control 1 (motorA)
 * - Pin 7: H-bridge control 2 (motorB)
 * - I2C: Load cell (HX711 via I2C, address 0x64)
 * 
 * PC Serial Commands:
 * - "ENABLE_TIMED 7" - Enable button for 7 seconds
 * - "ENABLE 1" - Enable button indefinitely
 * - "ENABLE 0" - Disable button
 * - "PUMP_OFF" - Turn off pump immediately
 * - "STATUS" - Get current status
 * 
 * Serial Output:
 * - Weight readings during dispensing
 * - Volume calculations
 * - Status messages
 */

#include <Wire.h>
#include <DFRobot_HX711_I2C.h>

DFRobot_HX711_I2C scale(&Wire, 0x64);

// -------- Pins --------
const int buttonPin = 2;
const int motorA = 6;
const int motorB = 7;

// -------- Liquid density (g/ml) --------
const float DENSITE_CREME = 1.00;  // adjust if needed

// -------- Variables --------
bool distributionEnCours = false;
float poidsDepart = 0.0;
bool sessionStarted = false;  // Track if session has started (first button press)
float poidsSessionStart = 0.0;  // Weight at session start (first button press)

// -------- PC Control Variables --------
bool buttonEnabled = false;
unsigned long enableStartTime = 0;
unsigned long enableDuration = 0;  // 0 = indefinite, >0 = timed
bool pumpRunning = false;

void setup() {
  Serial.begin(9600);
  Serial.setTimeout(100);

  pinMode(buttonPin, INPUT_PULLUP);
  pinMode(motorA, OUTPUT);
  pinMode(motorB, OUTPUT);

  digitalWrite(motorA, LOW);
  digitalWrite(motorB, LOW);

  // Initialize load cell
  Serial.println("Initializing load cell...");
  while (!scale.begin()) {
    Serial.println("HX711 not ready...");
    delay(1000);
  }

  Serial.println("SYSTEM_READY");
  Serial.println("WAITING_FOR_PC_COMMAND");
  Serial.println("Commands: ENABLE_TIMED <seconds>, ENABLE <0|1>, PUMP_OFF, STATUS");

  delay(1000);
}

void loop() {
  // Check for serial commands from PC
  checkSerialCommands();
  
  // Check if button enable has timed out
  checkButtonTimeout();
  
  // Read button state
  int buttonState = digitalRead(buttonPin);
  bool pressed = (buttonState == LOW);  // LOW = pressed (pullup)
  
  // Debug: Print button state when enabled (only occasionally to avoid spam)
  static unsigned long lastDebugTime = 0;
  if (buttonEnabled && (millis() - lastDebugTime > 500)) {
    Serial.print("DEBUG:BUTTON_STATE:");
    Serial.print(pressed ? "PRESSED" : "RELEASED");
    Serial.print(":RAW:");
    Serial.print(buttonState);
    Serial.print(":ENABLED:");
    Serial.println(buttonEnabled ? "YES" : "NO");
    lastDebugTime = millis();
  }
  
  // Control pump based on button state AND enable status
  if (buttonEnabled && pressed) {
    // Button is enabled and pressed - start dispensing
    
    // First button press of session → store session starting weight
    if (!sessionStarted) {
      poidsSessionStart = scale.readWeight();
      sessionStarted = true;
      Serial.print("SESSION_START:WEIGHT:");
      Serial.println(poidsSessionStart, 2);
    }
    
    // First moment of current press → store starting weight for this press
    if (!distributionEnCours) {
      poidsDepart = scale.readWeight();
      distributionEnCours = true;
      pumpRunning = true;
      Serial.println("DISTRIBUTION_START");
      Serial.println("PUMP_ON");
    }

    // Pump ON
    digitalWrite(motorA, HIGH);
    digitalWrite(motorB, LOW);

    // Read current weight
    float poidsActuel = scale.readWeight();

    // Calculate weight consumed from session start (cumulative)
    float poidsConsommeSession = poidsSessionStart - poidsActuel;
    if (poidsConsommeSession < 0) poidsConsommeSession = 0;
    
    // Calculate weight consumed from current press (for display)
    float poidsConsommePress = poidsDepart - poidsActuel;
    if (poidsConsommePress < 0) poidsConsommePress = 0;

    // Calculate volumes
    float volumeVerseSession = poidsConsommeSession / DENSITE_CREME;
    float volumeVersePress = poidsConsommePress / DENSITE_CREME;
    
    // Check limit: €10 = 100ml at €0.10 per ml
    const float MAX_VOLUME_ML = 100.0;
    bool limitReached = volumeVerseSession >= MAX_VOLUME_ML;

    // Send data to PC
    Serial.print("DATA:VOLUME:");
    Serial.print(volumeVerseSession, 1);
    Serial.print(":WEIGHT:");
    Serial.print(poidsConsommeSession, 2);
    Serial.print(":STATUS:PUMPING");
    if (limitReached) {
      Serial.print(":LIMIT_REACHED");
    }
    Serial.println();
    
    // Auto-stop if limit reached
    if (limitReached) {
      digitalWrite(motorA, LOW);
      digitalWrite(motorB, LOW);
      distributionEnCours = false;
      pumpRunning = false;
      Serial.println("LIMIT_REACHED:PUMP_STOPPED");
      Serial.print("FINAL_VOLUME:");
      Serial.print(volumeVerseSession, 1);
      Serial.print(":FINAL_WEIGHT:");
      Serial.println(poidsConsommeSession, 2);
    }

    delay(100);
    
  } else {
    // Button not pressed or disabled - stop pump
    
    // Pump OFF
    digitalWrite(motorA, LOW);
    digitalWrite(motorB, LOW);

    if (distributionEnCours) {
      distributionEnCours = false;
      pumpRunning = false;
      
      // Calculate final cumulative volume from session start
      float poidsFinal = scale.readWeight();
      float poidsTotalSession = poidsSessionStart - poidsFinal;
      if (poidsTotalSession < 0) poidsTotalSession = 0;
      float volumeTotalSession = poidsTotalSession / DENSITE_CREME;
      
      Serial.print("DISTRIBUTION_STOP:VOLUME:");
      Serial.print(volumeTotalSession, 1);
      Serial.print(":WEIGHT:");
      Serial.print(poidsTotalSession, 2);
      Serial.println();
      Serial.println("PUMP_OFF");
    }
  }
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
        Serial.print("BUTTON_ENABLED_TIMED:");
        Serial.print(seconds);
        Serial.println(":seconds");
      }
    }
    else if (command.startsWith("ENABLE")) {
      // Extract value (e.g., "ENABLE 1" or "ENABLE 0")
      int spaceIndex = command.indexOf(' ');
      if (spaceIndex > 0) {
        int value = command.substring(spaceIndex + 1).toInt();
        if (value == 1) {
          enableButtonIndefinite();
          Serial.println("BUTTON_ENABLED");
        } else {
          disableButton();
          Serial.println("BUTTON_DISABLED");
        }
      }
    }
    else if (command == "PUMP_OFF") {
      stopPump();
      Serial.println("PUMP_STOPPED");
    }
    else if (command == "STATUS") {
      // Send status report
      Serial.print("STATUS:BUTTON_ENABLED:");
      Serial.println(buttonEnabled ? "YES" : "NO");
      Serial.print("STATUS:PUMP_RUNNING:");
      Serial.println(pumpRunning ? "YES" : "NO");
      Serial.print("STATUS:DISTRIBUTING:");
      Serial.println(distributionEnCours ? "YES" : "NO");
      if (enableDuration > 0) {
        unsigned long remaining = enableDuration - (millis() - enableStartTime);
        Serial.print("STATUS:TIME_REMAINING:");
        Serial.print(remaining / 1000);
        Serial.println(":seconds");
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
      Serial.println("BUTTON_TIMEOUT:DISABLED");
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
  // Reset session tracking when button disabled
  sessionStarted = false;
  poidsSessionStart = 0.0;
  // Also stop pump when disabling button
  stopPump();
}

void stopPump() {
  digitalWrite(motorA, LOW);
  digitalWrite(motorB, LOW);
  pumpRunning = false;
  if (distributionEnCours) {
    distributionEnCours = false;
  }
}
