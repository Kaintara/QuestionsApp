# QuestionsApp
A cross-platform app designed mainly for mobile where a player can play questions locally with any amount of players. Questions is a game where each player is asked a question and one random player is asked a different question from everyone else. The goal is find out the player who was given the wrong question! 

For anyone taking a peek at my hackatime for this project, the unknown language is kivy as seen in the questions.kv files. It's used to develop the user interface for the game and makes it cross-platform!

To play on PC  (Windows):
Download and run the exe within the dist folder.

To play on moblie (Android):
Download app from [here](https://github.com/Kaintara/QuestionsApp/releases)

Reflections:
I made this website so I could have it on my phone and play with my friends without the need of whiteboards or a person coming up with the questions and managing the game. (That person was me...)

This app was extremely difficult to develop especially when using an extremely strict GUI module like kivy which was not intutive like python. It taught me to pay more attention to detail such as indentations.

Then packaging the app was also tricky as the paths for the files used became invalid once built using pyinstaller. I had to learn to circumvent this. Addtionally packaging the app into an apk file was extremely difficult for me as I was not sure how to use github actions nor the many dependancies that bulidozer, kivy and kivymd2 required!

This was for the Level UP Challenge - it lived up to its name...

[![Athena Award Badge](https://img.shields.io/endpoint?url=https%3A%2F%2Faward.athena.hackclub.com%2Fapi%2Fbadge)](https://award.athena.hackclub.com?utm_source=readme)
