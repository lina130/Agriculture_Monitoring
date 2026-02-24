# 🌿 Raspberry Pi Smart Agriculture Protection System
# (基于树莓派的智能农业监测与防护系统)

![Platform](https://img.shields.io/badge/Hardware-Raspberry_Pi-C51A4A.svg)
![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Database](https://img.shields.io/badge/Database-SQLite3-003B57.svg)

## 📝 Project Overview (项目简介)
This project is an automated agricultural environment management system built on the **Raspberry Pi hardware platform**. It integrates air sensors, soil sensors, and rain detection to provide a holistic view of plant health. 

本项目是基于 **Raspberry Pi（树莓派）硬件平台** 构建的自动化农业环境管理系统。它集成了空气、土壤及降雨监测，为植物生长提供全方位的数字化保障。

## ✨ Core Features (核心功能)
* **🖥️ Raspberry Pi Core**: Utilizes Raspberry Pi's GPIO for high-frequency sensor polling and actuator control.
  * *树莓派核心：利用树莓派 GPIO 实现高频传感器轮询与执行机构控制。*
* **💧 Soil & Rain Dual Protection**: Real-time monitoring of both overhead rain (triggering auto-shelter) and root-zone soil moisture.
  * *双重水分监测：同时监控上方降雨（触发自动挡雨）与根部土壤湿度。*
* **🎯 Customizable Focus Mode**: Architecture allows users to selectively monitor specific environmental factors to suit different plant species.
  * *动态监测重心：架构允许用户根据不同植物物种（如喜干或喜湿植物）自由选择监测重点。*
* **💾 Local Data Persistence**: Uses SQLite for localized, lightweight data logging of all environmental metrics and system actions.
  * *本地数据持久化：使用 SQLite 记录所有环境指标与系统保护动作，确保数据可回溯。*

## 📂 Project Structure (项目结构)
* `main_logger.py`: Main logic running on Raspberry Pi, handling the "Sense-Think-Act" loop.
* `view_data.py`: Data inspection utility to review historical growth environments.
* `reset_db.py`: Database maintenance tool.

## 🛠️ Hardware Stack (硬件清单)
* **Host**: Raspberry Pi (Model 3B+/4/5 recommended)
* **Air Sensor**: DHT11 (Temperature & Humidity)
* **Rain Sensor**: Digital/Analog Raindrop sensor
* **Soil Sensor**: Capacitive Soil Moisture sensor
* **Actuator**: Servo or Relay (for rain shelter mechanism)

## 🧠 Dynamic Logic (监测逻辑)
The system supports flexible monitoring priorities:
1. **Rain Priority**: For succulents and sensitive flowers (Auto-shelter is critical).
2. **Moisture Priority**: For water-intensive crops (Soil moisture triggers irrigation alerts).
3. **General Mode**: Balanced monitoring of all environmental variables.