Community: r/soccer. 
The reason I chose this community was because it has several types of discourse, those being surrounding the game and surrounding the players, in addition to discussion of major organizations. 
Labels:

Fan Highlight
Fans of the game doing something while obviously being fans of the game.
Sure Cases:
Japanese fans celebrating Daichi Kamada's late equalizer against Netherlands at the Shibuya crossing in Tokyo.
Huge Colombia fans gathering at the Angel of Independence in Mexico City ahead of their first World Cup match against Uzbekistan
Unsure Case:
Thierry Henry's reaction to Zlatan calling Alexi Lalas ignorant

Game Announcement
Announcement of game scores, highlights of game goals, pictures of teams, analysis of game stats, or replays of game events
Sure Cases:
Sorloth and Doski contest for a throw in - 55'
Only 5 men have ever scored 9 goals at a single FIFA World Cup, and 3 of them were in the 1950s
Unsure Case:
UEFA and LFP take a stand on cooling breaks: There are currently no plans to generalize this practice in European competitions like it happens during the world cup

Controversy/Criticism
criticism of players, teams, or the organization, or other world events affecting the game.
Sure Cases:
Iran forced to leav US immediately after World Cup draw with New Zealand
According to The Athletic, FOX didn't just annoy fans but also broke FIFA rules during the hydration breaks. Broadcasters were told the ad break shouldn't start within 20 seconds of the referee's whistle pausing play, and that they should return to the match feed at least 30 seconds before play.
Unsure Case:
The Somali referee Omar Abdulkadir Artan was interrogated and jailed in Miami, then sent back home because he has the same name as one of the leaders of the terrorist group Al Shabab

Player Actions
Players being highlighted for actions inside or outside the game, including management.
Sure Cases:
Lewandoski recieves a standing ovation as he is substituted after playing last time at home for FC Barcelona
Messi's interview after the hattrick against Algeria
Unsure Case:
Zidane signs a jersey for Pogma, Marcelo, Kaká, and Rodrygo in Brooklyn

Hard Edge Cases:
Player Interactions with Fans: This falls under Player Actions, if there is a player doing something, it prioritizes them.
Controversy surrounding players or fans: Controversies surrounding players are controversy, if the fans are doing something, that falls under fans.
Announcements from an unoffical source: If the announcements are stating a fact, they should be announcements rather than controversy or player actions.
Fan reactions to player actions: This falls under fan highlights, since the players aren't interacting with the fans. 

Data Collection Plan:
I will collect 200 posts from reddit. I will try to have primarily game announcements, since that is the most common, followed by player actions, fan highlights, and controversy, just due to their possibility of existing. If a label is underrepresented, which will most likely be controversy, I will prioritize gathering opinion pieces.

Evaluation Metrics:
I will evaluate using precision and recall for each class, checking the percentage of correct guesses made and how many articles were identified out of all the data. The reason I need both is so that the system isn't dominated by a single, most popular guess, and that it actually makes different guesses even if they are in the minority.

Denfinition of Success: 
The system should be able to correctly identify 2/3 of the correct answers for each category, that would mean that it is accurate for each category and doesn't penalize the uncommon.

AI Tool Plan:

Usage:
Label stress-testing: Ask AI to generate edge cases and test it to ensure the quality of the boundary.
Annotation Assistance: I will not use AI to pre-label examples.
Failure Analysis: I will first look for patterns in how the threads are structured, and try to see if all wrong guesses fall into the same category. I will mostly be looking for things involving fans and controversy, since those seem to be the most easily overlapped and thus confused.

Hypothesis:
The baseline mainly struggled with Player Actions, as that had the highest recall but the lowest accuracy. This means that it was incorrectly classifying many things as Player Actions. This makes sense as soccer players are major parts of the game, and their names would often be in situations that aren't necessarily their actions. I believe that Player Actions are being confused with Game Announcements, as both can contain player names, but Game Announcements focuses on the game rather than player responses and actions.

Wrong predictions: 7 / 36

--- #1 ---
Text:      Alexi Lalas called James Corden a "wanker" on live TV and the entire panel was stunned
True:      Controversy/Criticism
Predicted: Player Actions  (confidence: 0.52)

--- #2 ---
Text:      Uli Hoeneß: "Harry Kane is the best transfer we've ever made" Reporter: FC Barcelona are said to be interested, Uli Hoeneß: "FC Bayern is a buying club not a selling club, and Barcelona have no money ...
True:      Controversy/Criticism
Predicted: Player Actions  (confidence: 0.50)

--- #3 ---
Text:      Leipzig boss Marcel Schäfer hasn't ruled out leaving the club with immediate effect after the dismissal of Ole Werner. Schäfer was very unhappy about the decision and the way it happened with Jürgen K...
True:      Controversy/Criticism
Predicted: Player Actions  (confidence: 0.58)

--- #4 ---
Text:      Cape Verde’s Vozinha says U.S. visa issues stopped mom witnessing World Cup heroics
True:      Player Actions
Predicted: Controversy/Criticism  (confidence: 0.41)

--- #5 ---
Text:      New Zealand's Singh proud to blaze a trail for Sikh community at World Cup
True:      Player Actions
Predicted: Fan Highlight  (confidence: 0.48)

--- #6 ---
Text:      [Record] Liverpool will pay the remaining 2 years of Diogo Jota's contract to his family
True:      Game Announcement
Predicted: Player Actions  (confidence: 0.49)

--- #7 ---
Text:      Bruno Fernandes' reaction to Cristiano Ronaldo's missed chance
True:      Fan Highlight
Predicted: Player Actions  (confidence: 0.73)



