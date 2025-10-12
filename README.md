# QuestionsApp
A cross-platform app designed mainly for mobile where a player can play questions locally with any amount of players. Questions is a game where each player is asked a question and one random player is asked a different question from everyone else. The goal is find out the player who was given the wrong question! 

For anyone taking a peek at my hackatime for this project, the unknown language is kivy as seen in the questions.kv files. It's used to develop the user interface for the game and makes it cross-platform!

To play on PC:
Download and run the exe within the dist folder.

To play on moblie (Android):

Copy this repo https://github.com/Kaintara/AppBuild and clone it within an environment that contains Buildozer and its requirements use this link https://buildozer.readthedocs.io/en/latest/installation.html#targeting-android to help. 
Run in terminal: bulidozer init
Edit the bulidozer.spec file so the vaules are set as this:

    [app]
    title = GuessTheLiar
    package.name = guessliar
    package.domain = org.example
    source.dir = .
    source.include_exts = py,png,jpg,kv,ttf
    version = 1.0
    requirements = python3,kivy,kivymd
    icon.filename = my-icon.png

Run in terminal: bulidozer android release
An Apk file should be stored in /bin

Reflections:
I made this website so I could have it on my phone and play with my friends without the need of whiteboards or a person coming up with the questions and managing the game. (That person was me...)

This app was extremely difficult to develop especially when using an extremely strict GUI module like kivy which was not intutive like python. It taught me to pay more attention to detail such as indentations.

Then packaging the app was also tricky as the paths for the files used became invalid once built using pyinstaller. I had to learn to circumvent this.

I currently can not build the mobile version as buildozer is incompatible with Windows so I left instructions how set that up until I find a workaround.

This was for the Level UP Challenge - it lived up to its name.

[![Athena Award Badge](https://img.shields.io/endpoint?url=https%3A%2F%2Faward.athena.hackclub.com%2Fapi%2Fbadge)](https://award.athena.hackclub.com?utm_source=readme)
