*** Settings ***
Resource  resource.robot
Suite Setup  Open And Configure Browser
Suite Teardown  Close Browser

*** Test Cases ***
Front Page Lists All Game Modes
    Go To  ${HOME_URL}
    Get Element Count  form button  ==  3
    Get Text  id=moodi-a  ==  Ihminen vs. ihminen

Player Vs Player First Player Wins
    Start Game  a
    Get Text  id=moodi  ==  Ihminen vs. ihminen
    Play Human Move  k  s
    Score Should Be  1  0
    Ties Should Be  0

Player Vs Player Second Player Wins And Tie
    Start Game  a
    Play Human Move  k  p
    Play Human Move  s  s
    Score Should Be  0  1
    Ties Should Be  1

Missing Move Shows Error
    Start Game  a
    Click  id=pelaa
    Get Text  id=virhe  contains  Virheellinen siirto
    Score Should Be  0  0

Simple AI Plays Paper First
    Start Game  b
    Get Text  id=moodi  ==  Ihminen vs. tekoäly
    Play Human Move  k
    Get Text  id=viimeisin  ==  Ensimmäinen pelaaja: Kivi, toinen pelaaja: Paperi
    Score Should Be  0  1

Improved AI Game Can Be Played
    Start Game  c
    Get Text  id=moodi  ==  Ihminen vs. parannettu tekoäly
    Play Human Move  p
    Get Text  id=viimeisin  ==  Ensimmäinen pelaaja: Paperi, toinen pelaaja: Kivi
    Score Should Be  1  0

Game Ends With Three Wins And Two Win Lead
    Start Game  a
    FOR  ${i}  IN RANGE  2
        Play Human Move  k  s
    END
    Get Element Count  id=voittaja  ==  0
    Play Human Move  k  s
    Score Should Be  3  0
    Get Text  id=voittaja  contains  ensimmäinen
    Get Element Count  id=pelaa  ==  0

Three Wins Without Two Win Lead Does Not End Game
    Start Game  a
    Play Human Move  k  s
    Play Human Move  k  s
    Play Human Move  k  p
    Play Human Move  k  p
    Play Human Move  k  s
    Score Should Be  3  2
    Get Element Count  id=voittaja  ==  0
    Play Human Move  s  k
    Play Human Move  s  k
    Score Should Be  3  4
    Get Element Count  id=voittaja  ==  0
    Play Human Move  s  k
    Score Should Be  3  5
    Get Text  id=voittaja  contains  toinen

Ties Do Not Affect Ending
    Start Game  a
    Play Human Move  k  s
    Play Human Move  k  s
    FOR  ${i}  IN RANGE  3
        Play Human Move  p  p
    END
    Get Element Count  id=voittaja  ==  0
    Ties Should Be  3

Game Against AI Ends And Moves Are Blocked
    Start Game  b
    FOR  ${move}  IN  s  k  p
        Play Human Move  ${move}
    END
    Score Should Be  3  0
    Get Text  id=voittaja  contains  ensimmäinen
    Get Element Count  id=pelaa  ==  0

Round History Lists All Rounds
    Start Game  a
    Play Human Move  k  s
    Play Human Move  p  p
    Get Element Count  css=#historia li  ==  2
    Get Text  css=#historia li >> nth=1  ==  Paperi – Paperi

Quitting Returns To Front Page
    Start Game  b
    Click  id=lopeta
    Get Element Count  id=moodi-a  ==  1
