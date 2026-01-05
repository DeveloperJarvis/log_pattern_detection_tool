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
# pattern_detector MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from collections import defaultdict


# --------------------------------------------------
# pattern detector
# --------------------------------------------------
class PatternDetector:
    def __init__(self, patterns):
        self.patterns = patterns
        self.pattern_counts = defaultdict(int)
    
    def detect(self, line):
        matches = {}
        for name, regex in self.patterns.items():
            match = regex.search(line)
            if match:
                matches[name] = match.group()
                self.pattern_counts[name] += 1
        return matches
