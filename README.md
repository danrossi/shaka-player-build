# Shaka Player Build

Create a custom shaka player release build exposing api properties as needed to the `externs/shaka.js` file.

The motivation for this project is to expose the `mediaSourceEngine_` property to capture appended byte data as no api event is provided.

## Build the project

```
python buildshaka.py
```