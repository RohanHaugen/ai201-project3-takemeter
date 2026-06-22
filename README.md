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

Data Collection Source: r/soccer, obtained through collecting the jsons of the 100 most popular posts of the month and year, along with the 100 most recent posts and outputting them while excluding duplicates to another json file. Additional data points were collected from the next 100 most popular posts of the year for additional training for Controversy/Criticism and Fan Highlight.
Labeling Process: 
Each post was read and assigned one of four labels, as explained above. Additional posts were sourced by label in order to specifically increase training data available for labels with low post counts.
Label Distribution:
Game Announcement: 79
Player Actions: 58
Fan Highlight: 63
Controversy/Criticism: 47
Total: 236

Difficult to Label Examples:
Dan Ndoye bicycle kick attempt against Bosnia & Herzegovina: Either Game Announcement or Player Actions as it is about a player but the player did an action, decided as Game Announcement due to being a fact and directly about the game.
Hilarious meme-worthy moment in the Czechia vs South Africa fixture: Difficult to put into any category, put into Fan Highlight since it is about the fans reacting to the game, as the game isn't supposed to be funny and no players are mentioned, and there is no controversy.
Cape Verde's Vozinha says U.S. visa issues stopped mom witnessing World Cup heroics: This and other situations are either Player Actions or Controversy/Criticism, due to this being the player explaining something rather than a criticism from an outsider, placed into Player Actions.
Fine-Tuning Approach:
Base Model: DistilBERT
Training Setup: 
training_args = TrainingArguments(
    output_dir="./takemeter-model",
    num_train_epochs=6,
    per_device_train_batch_size=16,
    per_device_eval_batch_size=32,
    learning_rate=2e-5,
    weight_decay=0.01,
    warmup_steps=50,
    eval_strategy="epoch",
    save_strategy="epoch",
    save_total_limit=1,
    load_best_model_at_end=True,
    metric_for_best_model="accuracy",
    logging_steps=10,
    report_to="none",
)
Hyperparameter Decision: 
One specific decision made was the increase of training epochs from 3 to 6, this was mainly due to not enough training that resulted in the model just predicting Game Announcement occurred, then later just Player Actions when more of those were added.

Baseline Description: 
Prompt:You are classifying posts from r/soccer, a large football discussion community on Reddit.
Assign each post to exactly one of the following categories.
 
Game Announcement: A post reporting a match result, goal, stat, lineup, transfer confirmation, trophy win, or any factual update about what happened in a game or competition.
Example: "Czech Republic 1 - [1] South Africa - Teboho Mokoena penalty 83'"
 
Player Actions: A post focused on something a specific player or manager said, did, or experienced — on or off the pitch — where the individual is the subject, not the match outcome or fan reaction.
Example: "Manuel Neuer: 'For me it is clear that this is my last tournament.'"
 
Fan Highlight: A post capturing fan behaviour, atmosphere, or community moments — celebrations, chants, clean-ups, watch parties, or fan-to-fan interactions that make football culture what it is.
Example: "Japanese fans stayed behind to clean up after the match vs Netherlands"
 
Controversy/Criticism: A post expressing criticism, outrage, or debate about a decision, institution, policy, or person in football — VAR calls, FIFA governance, broadcaster behaviour, managerial decisions, or political incidents involving the sport.
Example: "FIFA's World Cup 'hydration breaks' are a money-grabbing disgrace: Gianni Infantino is selling football's soul to broadcasters"
 
Respond with ONLY the label name.
Do not explain your reasoning.
Valid labels:
Game Announcement
Player Actions
Fan Highlight
Controversy/Criticism


How Results were Collected:
A response was generated from groq that used max 20 tokens to match the output to one of several label options, with an invalid response being None. If any missing labels were generated, the program would say that something was wrong with the prompt.


Evaluation Report:

Models Evaluated:
Baseline: Llama-3.3-70b-versatile, structured system prompt defining four labels with one example per label
Fine-tuned: DistilBERT as a base, fine-tuned on 236 labeled r/soccer posts, no settings were changed from the default provided.

Overall Accuracy  Accuracy    Macro F1    Weighted F1
Baseline          0.694       0.68        0.70
Fine-tuned        0.806       0.79        0.81

The fine-tuned model performed better, the improvements are only at around +0.11, but the improvement is there. 

Per-class metrics (baseline):
                       precision    recall  f1-score   support

    Game Announcement       1.00      0.67      0.80        12
Controversy/Criticism       0.60      0.43      0.50         7
       Player Actions       0.50      1.00      0.67         9
        Fan Highlight       1.00      0.62      0.77         8

Per-class metrics (fine-tuned model):
                       precision    recall  f1-score   support

    Game Announcement       1.00      0.92      0.96        12
Controversy/Criticism       0.80      0.57      0.67         7
       Player Actions       0.58      0.78      0.67         9
        Fan Highlight       0.88      0.88      0.88         8

Confusion Matrix:
Row: True, Column: Predicted

    GA  CC  PA  FH
GA  11  0   1   0

CC  0   4   3   0

PA  0   1   7   1

FH  0   0   1   7

Wrong Predictions:
--- #7 ---
Text:      Bruno Fernandes' reaction to Cristiano Ronaldo's missed chance
True:      Fan Highlight
Predicted: Player Actions  (confidence: 0.73)

This error was caused by an incorrect labeling of data, as mostly evident by the very high confidence score. The error was caused by not enough understanding of soccer players enhanced by by this being the last data piece in the original dataset.

--- #4 ---
Text:      Cape Verde’s Vozinha says U.S. visa issues stopped mom witnessing World Cup heroics
True:      Player Actions
Predicted: Controversy/Criticism  (confidence: 0.41)

While this is a controversy, this is the player saying that they are speaking out about this, rather than external criticism.

--- #5 ---
Text:      New Zealand's Singh proud to blaze a trail for Sikh community at World Cup
True:      Player Actions
Predicted: Fan Highlight  (confidence: 0.48)

This likely was flagged as fan highlight due to the mention of community, but this is a player action.

Sample Classifications Table
Post:                                                                         True Label               Predicted              Confidence 
Czech Republic 1 - [1] South Africa - Teboho Mokoena penalty 83               Game Announcement        Game Announcement      0.97       
Japanese fans stayed behind to clean up after the match vs Netherlands        Fan Highlight            Fan Highlight          0.91     
FIFA's hydration breaks are a money-grabbing disgrace                         Controversy/Criticism    Controversy/Criticism  0.88
Alexi Lalas called James Corden a 'wanker' on live TV                         Controversy/Criticism    Player Actions         0.52
Cape Verde's Vozinha says U.S. visa issues stopped mom witnessing heroics     Player Actions           Controversy/Criticism  0.41

The Japanese fans cleaning up post was classified as a fan highlight due to many other posts having similar format, in addition to containing the word "fans" while not containing any player names or scores. This made it clear that it was a fan highlight post.

Reflection:
The first iteration of the fine-tuning resulted in a model that only predicted Game Announcement as that was the most prevelant label. After adding more data to the samller categories, the new problem is a split between player actions and Controversy/Criticism. This is a hard label to distinguish between, and the misclassified cases are hard to place. 

Spec Reflection:
The spec was very helpful in terms of classifying different labels, it was very successful, as the only misclassification was a mistake rather than a label confusion. One way my implementation diverged from the spec was when I obtained more than 200 reddit posts, which was due to the lack of enough controversy and player action posts. 

AI Usage Section:

Use 1:
Data Collection Scripting: Claude was asked to produce a script using Reddit's CRAW API in order to obtain enough Reddit posts to fulfill the goal. This was not successful as Reddit's APIs all require access to be granted now. An alternate solution was found, that being manually saving several reddit page jsons and extracting posts from that instead. This worked well, and provided a good way of gathering data without needing to manually copy and paste 200 post titles. 

Use 2:
Additional Data Collection: Claude was asked to find 10-15 controversy/criticism posts from the json containing the top 200 posts of the year, and add them to the csv. It was then asked to find 5-10 fan highlight posts from the same set to further improve the accuracy of the model. These were reviewed and found to be accurate labels, but the changes besides that were limited to declaring them as ai-labeled.