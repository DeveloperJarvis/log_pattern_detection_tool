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
# run_detection MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import sys
import os

# Add project root to PYTHONPATH
PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)
sys.path.insert(0, PROJECT_ROOT)

import logging

from config.config import (
    PATTERNS,
    ANOMALY_WINDOW_SIZE,
    ERROR_THRESHOLD_MULTIPLIER,
    LOG_FILE,
)

from src.log_reader import stream_log_file
from src.pattern_detector import PatternDetector
from src.anomaly_detector import AnomalyDetector
from src.storage import ResultStore
from src.report import Reporter

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)


def main():
    if len(sys.argv) != 2:
        print("Usage: run_detection.py <log_file>")
        sys.exit(1)
    
    log_file = sys.argv[1]

    detector = PatternDetector(PATTERNS)
    anomaly_detector = AnomalyDetector(
        ANOMALY_WINDOW_SIZE,
        ERROR_THRESHOLD_MULTIPLIER,
        burst_size=5
    )
    store = ResultStore()

    for line in stream_log_file(log_file):
        matches = detector.detect(line)
        if matches:
            store.store_match(line, matches)
        
        is_error = "ERROR" in matches.values()
        anomaly = anomaly_detector.update(is_error, line)

        if anomaly:
            store.store_anomaly(anomaly)
            logging.warning(f"Anomaly detected: {anomaly}")
    
    Reporter.print_summary(detector, store)


if __name__ == "__main__":
    main()
