*** Settings ***
Library  Browser

*** Variables ***
${SERVER}     localhost:5001
${HOME_URL}   http://${SERVER}
${BROWSER}    chromium
${HEADLESS}   true

*** Keywords ***
Open And Configure Browser
    New Browser  browser=${BROWSER}  headless=${HEADLESS}
    New Context
    New Page  about:blank

Start Game
    [Arguments]  ${mode}
    Go To  ${HOME_URL}
    Click  id=moodi-${mode}

Play Human Move
    [Arguments]  ${first}  ${second}=${EMPTY}
    Check Checkbox  id=eka-${first}
    IF  $second
        Check Checkbox  id=toka-${second}
    END
    Click  id=pelaa

Score Should Be
    [Arguments]  ${first}  ${second}
    Get Text  id=tilanne  ==  Pelitilanne: ${first} - ${second}

Ties Should Be
    [Arguments]  ${ties}
    Get Text  id=tasapelit  ==  Tasapelit: ${ties}
