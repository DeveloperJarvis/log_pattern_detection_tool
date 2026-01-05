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
# config MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import os
import re


PATTERNS = {
    "timestamp": re.compile(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}"),
    "log_level": re.compile(r"\b(INFO|WARNING|ERROR|DEBUG|CRITICAL)\b"),
    "error_code": re.compile(r"\bERR\d{3,5}\b"),
}

# ANOMALY_WINDOW_SIZE = 50
ANOMALY_WINDOW_SIZE = 10
# ERROR_THRESHOLD_MULTIPLIER = 3
ERROR_THRESHOLD_MULTIPLIER = 1.5

LOG_FILE = os.path.join("logs", "tool_execution.log")
