#!/bin/bash
# käynnistää web-sovelluksen taustalle, ajaa Robot-testit ja sammuttaa sovelluksen
uv run python src/app.py &
APP_PID=$!
sleep 3
uv run robot --outputdir robot-results src/tests
STATUS=$?
kill $APP_PID
exit $STATUS
