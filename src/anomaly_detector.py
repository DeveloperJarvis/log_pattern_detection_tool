# --------------------------------------------------
# -*- Python -*- Compatibility Header
#
# Copyright (C) 2023 Developer Jarvis (Pen Name)
#
# This file is part of the Log Pattern Detection Tool Library. This library is free
# software; you can redistribute it and/or modify it under the
# terms of the GNU General Public License as published by the
# Free Software Foundation; either version 3, or (at your option)
# any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#
# Log Pattern Detection Tool - Find patterns and anomalies in large log files
#                       Skills: streaming I/O, algorithms, regex
#
# Author: Developer Jarvis (Pen Name)
# Contact: https://github.com/DeveloperJarvis
#
# --------------------------------------------------

# --------------------------------------------------
# anomaly_detector MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from collections import deque
from statistics import mean, stdev


# --------------------------------------------------
# anomaly detector
# --------------------------------------------------
class AnomalyDetector:
    def __init__(self, window_size, threshold_multiplier,
                 burst_size=5):
        self.window = deque(maxlen=window_size)
        self.threshold_multiplier = threshold_multiplier
        self.burst_size = burst_size
        self.anomalies = []
    
    def update(self, is_error, line):
        self.window.append(1 if is_error else 0)

        # --------- Rule 1: Error burst detection ---------
        if len(self.window) >= self.burst_size:
            recent = list(self.window)[-self.burst_size:]
            if all(recent):
                anomaly = {
                    "type": "ERROR_BURST",
                    "count": self.burst_size,
                    "line": line
                }
                self.anomalies.append(anomaly)
                return anomaly

        # --------- Rule 2: Statistical spike detection ---------
        if len(self.window) < self.window.maxlen:
            return None
        
        avg = mean(self.window)
        deviation = stdev(self.window) if len(self.window) > 1 else 0

        if deviation > 0 and avg > self.threshold_multiplier * deviation:
            anomaly = {
                "type": "ERROR_SPIKE",
                "error_rate": round(avg, 3),
                "line": line
            }
            self.anomalies.append(anomaly)
            return anomaly
        
        return None
