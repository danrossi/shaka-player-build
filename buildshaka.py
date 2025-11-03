#!/usr/bin/env python3
#
# Copyright 2016 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Builds the dependencies, runs the checks, and compiles the library."""

import argparse

import sys

sys.path.append("shaka-player/build/")

import build
import compiler
import gendeps
import generateLocalizations
import shakaBuildHelpers

import os
import re


def main(args):

  # Make the dist/ folder, ignore errors.
  base = shakaBuildHelpers.get_source_base()

  try:
    os.mkdir(os.path.join(base, 'dist'))
  except OSError:
    pass


  build_args = [
    '--name', 'compiled', '+@complete', '-@ui', '-@polyfillForUI',  '+externs/shaka.js', '--force',
  ]

  if build.main(build_args + ['--mode', "release"]) != 0:
    return 1
  
  return 0

if __name__ == '__main__':
  shakaBuildHelpers.run_main(main)
