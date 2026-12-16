*** Settings ***
Library    Browser

*** Variables ***
${SERVER}       http://127.0.0.1:8000
${HEADLESS}     true

*** Keywords ***
Open Game In Browser
    New Browser    browser=chromium    headless=${HEADLESS}
    New Context
    New Page    ${SERVER}

Start Game
    [Arguments]    ${mode}
    Click    css=label.mode-card:has(input[value="${mode}"])
    Click    text=Aloita peli

Choose Move
    [Arguments]    ${move}
    Click    css=label.move-choice:has(input[value="${move}"])
    Click    css=.round-form button[type="submit"]

Player 1 Wins A Round
    Choose Move    s
    Choose Move    p

Player 2 Wins A Round
    Choose Move    p
    Choose Move    s

Reset Game And Open Home Page
    Go To    ${SERVER}
    ${game_is_open}=    Get Element Count    css=.game-panel
    IF    ${game_is_open} > 0
        Click    text=Vaihda peli
    END
    Go To    ${SERVER}
