*** Settings ***
Resource         resource.robot
Suite Setup      Open Game In Browser
Suite Teardown   Close Browser
Test Setup       Reset Game And Open Home Page

*** Test Cases ***
Home Page Shows All Game Modes
    Get Title    ==    Kivi · Paperi · Sakset
    Get Text    css=#setup-title    ==    Valitse pelimuoto
    Get Text    css=.mode-list    contains    Ihminen vastaan ihminen
    Get Text    css=.mode-list    contains    Tekoäly
    Get Text    css=.mode-list    contains    Parannettu tekoäly

Two Players Can Finish A Round And See The Score
    Start Game    a
    Get Text    css=#game-title    ==    Valitse siirtosi
    Get Text    css=.scoreboard    contains    0

    Choose Move    s
    Get Text    css=.turn-notice    contains    Siirto tallennettu
    Get Text    css=.history-heading    contains    0

    Choose Move    p
    Get Text    css=.scoreboard    contains    1
    Get Text    css=.history-row    contains    Sakset · Paperi
    Get Text    css=.round-result    ==    Pelaaja 1 voitti

Game Ends Only After A Three-Win Lead Of Two
    Start Game    a
    Player 1 Wins A Round
    Player 2 Wins A Round
    Player 1 Wins A Round
    Player 2 Wins A Round
    Player 1 Wins A Round
    Get Text    css=.score-player:first-child strong    ==    3
    Get Text    css=.score-player.opponent strong    ==    2
    Get Text    css=#game-title    ==    Valitse siirtosi
    Get Element Count    css=.game-result    ==    0

    Player 2 Wins A Round
    Player 1 Wins A Round
    Get Text    css=.score-player:first-child strong    ==    4
    Get Text    css=.score-player.opponent strong    ==    3
    Get Text    css=#game-title    ==    Valitse siirtosi

    Player 1 Wins A Round
    Get Text    css=.score-player:first-child strong    ==    5
    Get Text    css=.score-player.opponent strong    ==    3
    Get Text    css=#game-title    ==    Peli päättyi
    Get Text    css=.game-result    ==    Pelaaja 1 voitti pelin!

Three Wins And A Two-Point Lead Can End The Game At Three
    Start Game    a
    Player 1 Wins A Round
    Player 2 Wins A Round
    Player 1 Wins A Round
    Player 1 Wins A Round
    Get Text    css=.score-player:first-child strong    ==    3
    Get Text    css=.score-player.opponent strong    ==    1
    Get Text    css=#game-title    ==    Peli päättyi
    Get Text    css=.game-result    ==    Pelaaja 1 voitti pelin!

Switching Game Returns To Game Selection
    Start Game    b
    Get Text    css=.game-header    contains    Tekoäly
    Click    text=Vaihda peli
    Get Text    css=#setup-title    ==    Valitse pelimuoto

Player Can Play Against The Improved AI
    Start Game    c
    Choose Move    k
    Get Text    css=.history-heading    contains    1
    Get Text    css=.history-row    contains    Kivi
