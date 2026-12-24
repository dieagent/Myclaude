"""Ten more solution pages. Same shape as in content.py, written shorter: N() fills in the keys."""
import content as Q
import lib


def N(slug, icon, name, tag, cat, card, title, desc, h1, text, chat, problem, work, beyond, guides, faq):
    lib.SOLUTIONS.append(dict(slug=slug, icon=icon, name=name, tag=tag, cat=cat, card=card, title=title + " | Ton'y Ai", desc=desc, h1=h1, text=text, chat=chat,
                              problem=problem, work=work, beyond=beyond, guides=guides, faq=faq))


GROW, SELL, CLIENT, DATE = "Grow a channel", "Promote a product", "Work with clients", "Reach people by a date"
next(s for s in lib.SOLUTIONS if s["slug"] == "agencies")["cat"] = CLIENT

N("creators", "spark", "Creators", "Making posts people love", GROW,
  "You make the content. Ton'y helps you find words and an audience for it, so more people see your work.",
  "Telegram ads for creators", "Writers, artists, podcasters: describe your channel to Ton'y and plan a Telegram ad with an audience, a text and a budget in one chat.",
  "You make it.<br>Let people find it", "Tell Ton'y what you create and who loves it. It plans the audience, writes the ad and waits for your approval, while you go back to your work.",
  ["me:I post one short comic every morning", "bot:Lovely. What do readers say about it?", "me:That it makes the bus ride better", "bot:Then the bus ride is our first ad idea."],
  ("Making is fun. Promoting is not", "Many creators would rather draw ten pages than write one line about themselves.", [("pen", "Selling yourself feels odd", "Describing your own work in one sentence is harder than making it."), ("search", "Good work stays hidden", "People cannot follow a channel they have never seen."), ("calendar", "Little time left", "Every hour spent on settings is an hour without a new post.")]),
  ("What Ton'y does for creators", [
      ("Channel reading", "It looks at your work first", "Ton'y reads your public channel to understand its topic before it suggests anything.", ["Works with public channels", "No long form to fill in", "Correct it in one sentence"], ["me:Here is my channel. What is it about?", "bot:Short comics about everyday life, mostly funny, sometimes tender.", "me:Yes, keep that tone"]),
      ("Ad copy", "Words that sound like you", "Get several versions of the text and change them until they feel right.", ["Different openings to compare", "Your tone, not a sales voice", "Short enough for a Telegram ad"], ["bot:**A.** A small comic for your bus ride. Every morning.|**B.** Everyday life, drawn. One page a day.", "me:A. Without the word small"]),
      ("Targeting", "Readers with the same taste", "Get suggestions for topics, similar channels and search keywords, each with a reason.", ["Neighbour topics you may not expect", "Countries and languages", "You choose what stays"], ["me:Who else would like it?", "bot:People who follow humour, books and city life.|I would begin with humour and books."])]),
  ("Good for one-person channels", "No team, no designer, no ads manual.", [("shield", "You approve", "Nothing launches until you say yes to the exact preview."), ("bell", "Daily briefing", "A summary at the time you choose, so you can keep creating."), ("wallet", "Clear costs", "Credits for the AI and TON for the ads, shown separately.")]),
  ["write-a-brief", "targeting", "first-campaign"],
  [("Can I promote a podcast or a newsletter?", "You can tell Ton'y about a channel, a product or a bot. If your podcast has a Telegram channel, begin with that."), ("Will the ad sound like an ad?", "You decide. Tell Ton'y which tone fits you and what you would never say."), Q.Q_XP, Q.Q_SPEND, Q.Q_LANG])

N("e-commerce", "gem", "Online shops", "Selling products online", SELL,
  "Pick the one product that opens the door. Ton'y plans the audience and writes an ad that fits it.",
  "Telegram ads for online shops", "Plan Telegram ads for your online shop by chatting: choose a product, find the audience, write the ad and approve one campaign card.",
  "One good product.<br>One clear ad", "Tell Ton'y what you sell. Together you choose the product to show first, the people who may like it and the words that fit into a short ad.",
  ["me:We sell handmade candles", "bot:Which one do people buy again?", "me:The one that smells of rain", "bot:That is a strong start. I will write the ad around it."],
  ("Three hundred products, 160 characters", "A shop is wide. An ad is narrow. Choosing is the hard part.", [("layers", "What to show first?", "Everything at once says nothing. One product tells a story."), ("target", "Who is it for?", "The person who buys a gift is not the person who buys for the office."), ("wallet", "Costs in many places", "You want to see the ad budget without opening three tools.")]),
  ("What Ton'y does for online shops", [
      ("Plan by chat", "Choose the product that opens the door", "Talk through what is in stock, what sells again and what is easy to explain.", ["One product, one goal", "Ideas for seasons and occasions", "Change your mind any time"], ["me:Candle or gift box?", "bot:The candle. It needs one sentence.|The box is a good second campaign."]),
      ("Ad copy", "A detail instead of a discount", "Ton'y writes versions that show what is special, without loud words.", ["No invented claims", "Several versions", "Shorter, calmer or clearer on request"], ["bot:**A.** A candle that smells of rain. Made by hand.|**B.** Handmade scents, shown here first.", "me:A, and add the city"]),
      ("Reports", "Compare it with your orders", "Export the campaign report and put it next to your shop's own numbers.", ["Spend, views, clicks and joins", "Easy to share", "One place for all campaigns"], ["me:Export the report for last week", "bot:Ready. You can compare it with your orders now."])]),
  ("Good to know for shops", "Ton'y does the ad planning. Your shop stays as it is.", [("tv", "Channel or bot", "Promote your shop's channel, a product or an order bot."), ("image", "Ad images, coming soon", "An image in the Telegram Ads format from your brief. In testing now."), ("shield", "Telegram reviews ads", "Some goods are not allowed in ads. Telegram makes the decision.")]),
  ["write-a-brief", "check-before-approve", "read-your-dashboard"],
  [("Does Ton'y connect to my shop system?", "No. Ton'y plans Telegram campaigns. You can compare its report with your own orders."), ("Can I promote a discount?", "Yes, if it is true and clear. Say how much, on what and until when."), Q.Q_SPEND, Q.Q_TON, Q.Q_LIVE])

N("small-business", "wallet", "Small businesses", "Serving people nearby", SELL,
  "A bakery, a salon, a repair shop: tell Ton'y what is special and where you are. It keeps the plan small.",
  "Telegram ads for small businesses", "A small business does not need a marketing team to plan a Telegram ad. Chat with Ton'y about your offer, your area and your budget.",
  "Small business.<br>Small, clear plan", "You know your customers by name. Ton'y helps you reach a few more of them, with a budget you choose and one card to approve.",
  ["me:I have a small bakery in Andheri", "bot:What do people ask for in the morning?", "me:If the walnut bread is ready", "bot:Perfect. Then the channel tells them, and the ad says so."],
  ("You already have a full-time job", "Between customers, suppliers and the till there is no room for an ads course.", [("book", "Too many terms", "CPM, CTR, bids: words that nobody uses at the counter."), ("globe", "Too wide", "You need people from your area, not from everywhere."), ("wallet", "Every coin counts", "You want to know the amount before anything starts.")]),
  ("What Ton'y does for small businesses", [
      ("Plan by chat", "Explain it like you would to a customer", "Say what you offer and what is special. Ton'y asks for the rest.", ["No ads experience needed", "Terms explained when you ask", "Between two customers is enough"], ["me:What is a CPM?", "bot:The price for a thousand views of your ad.|We can keep the total small."]),
      ("Targeting", "Places where locals read", "Get suggestions for your country, language and local channels.", ["City and news channels", "Search words with your area", "A reason for each idea"], ["me:Only people near Andheri please", "bot:A single area cannot be set exactly.|I suggest Mumbai channels and the name Andheri in the ad."]),
      ("Campaign preview", "See the full amount first", "The ad, targeting, budget and days are on one card before you decide.", ["No hidden step", "Change anything", "Approve when you are ready"], ["bot:Your card is ready:|[gem] Budget  [calendar] 7 days", "buttons:[check] Approve|Change"])]),
  ("People behind it", "Ton'y is made by Teles Ads, with human support on Telegram.", [("chat", "No new app", "It works inside Telegram, on the phone you already use."), ("globe", "English and Hindi", "Chat in the language that is easier for you."), ("bell", "A short daily summary", "Set a time and read it with your tea.")]),
  ["first-campaign", "credits-and-ton", "check-before-approve"],
  [("Can Ton'y show my ad only in my street?", "No. It suggests countries, languages, topics, channels and search keywords. Local channels bring you closest."), ("Do I need a Telegram channel?", "You need something to promote, such as a channel or a bot. A channel with news from your shop is a good start."), Q.Q_XP, Q.Q_FREE, Q.Q_HELP])

N("freelancers", "pen", "Freelancers", "Looking for the next project", CLIENT,
  "Show how you work, not only that you are available. Ton'y helps you put it into one short line.",
  "Telegram ads for freelancers", "Designers, writers, developers: plan a Telegram ad for your channel or service with Ton'y, from audience to approval, in one chat.",
  "Good at your work.<br>Easier to find", "Tell Ton'y what you do and for whom. It helps you find the one sentence that explains it and plans a small campaign around it.",
  ["me:I design menus for small restaurants", "bot:Just menus?", "me:Yes, only menus", "bot:Great. That is rare, and it fits into five words."],
  ("Between projects, there is silence", "When you work, you have no time to look for clients. When you look, you have no income.", [("chat", "Hard to describe", "\"I do design\" could be anyone. Your real strength is more exact."), ("users", "The wrong requests", "Messages from people who need something else, or nothing at all."), ("wallet", "A careful budget", "You want to try with a little, and stop when you like.")]),
  ("What Ton'y does for freelancers", [
      ("Plan by chat", "Find your one sentence", "Ton'y asks about your best projects until the offer is clear.", ["One service, one kind of client", "Questions instead of forms", "A brief you can use again"], ["me:My best client was a small cafe", "bot:Why the best?", "me:They sold more desserts after the new menu", "bot:Tell that story in your channel."]),
      ("Ad copy", "Modest and still strong", "Get texts that are clear without bragging.", ["No superlatives", "Facts instead of claims", "Several versions"], ["bot:**A.** Menus that are easy to read. For small restaurants.|**B.** I design menus. Only menus.", "me:B makes me smile"]),
      ("Targeting", "Where your clients read", "Look for the clients' topics, not for other freelancers.", ["Industry channels", "Search words clients use", "Countries you can work with"], ["me:Design channels?", "bot:Designers read those. Restaurant owners read food business channels."])]),
  ("Fits between two projects", "Start when you have time and pause the conversation when you do not.", [("shield", "Nothing starts alone", "The plan waits for your approval, also for a week."), ("spark", "Choose the Teles version", "V1 for small edits, V3 for hard questions."), ("file", "Learn from the report", "See what brought people and use it next time.")]),
  ["write-a-brief", "first-campaign", "credits-and-ton"],
  [("What should the ad lead to?", "A channel with a few of your projects works well. People can look around before they write to you."), ("Can Ton'y find clients for me?", "It plans ads that help the right people notice you. It cannot promise requests or orders."), Q.Q_SPEND, Q.Q_FREE, Q.Q_INSTALL])

N("social-media-managers", "bell", "Social media managers", "Running several channels", CLIENT,
  "Several channels, several voices. Plan each campaign in the same chat and keep the reports ready to share.",
  "Telegram ads for social media managers", "Manage several Telegram channels? Plan each ad campaign with Ton'y: targeting, texts, preview and a report you can export.",
  "Many channels.<br>One place to plan", "You already juggle posts, comments and calendars. Ton'y takes over the preparation of Telegram ads, one brief at a time.",
  ["me:Today: the yoga studio and the bookshop", "bot:Let us start with the studio. What is the goal?", "me:Trial lessons", "bot:Got it. The bookshop is next."],
  ("Your day has too many tabs", "Ads come on top of posts, replies and reports.", [("sliders", "Every channel is different", "The voice of a yoga studio does not fit a bookshop."), ("users", "Approvals take time", "You need something clear to send to the person who decides."), ("chart", "Friday is report day", "Numbers have to be collected before anyone can go home.")]),
  ("What Ton'y does for social media managers", [
      ("Ad copy", "Keep the voices apart", "Describe the tone of each channel, then ask for texts that fit.", ["A tone in one sentence", "Words to avoid", "Several versions per channel"], ["me:Bookshop: dry humour, no emoji", "bot:**A.** Books for people who read the last page first.", "me:Exactly that"]),
      ("Campaign preview", "One card to discuss", "The ad, targeting, budget and days together. Easy to go through with your client or boss.", ["Everything on one card", "Changes in the chat", "Nothing starts before approval"], ["me:The client wants three days less", "bot:Updated. The new card is ready to check."]),
      ("Reports", "Friday gets shorter", "Create a campaign report, export it and add your own words.", ["Results in one place", "Export and share", "Ask what a number means"], ["me:Report for the studio, last week", "bot:Ready to export.|Shall I explain the joins in one sentence?"])]),
  ("Made for daily work", "It is a chat, so it fits between two comments.", [("bell", "Daily briefing", "A summary at a fixed time, before your first meeting."), ("image", "My creatives", "Ad images are kept for 30 days. Images are coming soon for everyone."), ("wallet", "Separate balances", "Credits and ad budget never mix.")]),
  ["read-your-dashboard", "write-a-brief", "check-before-approve"],
  [("Does Ton'y publish posts in my channels?", "No. Ton'y plans ads. Posts stay in your own workflow."), ("Can my client approve the campaign?", "You approve in your own Telegram account. Show your client the preview first and get their yes."), ("Can I share a report?", "Yes. You can export campaign reports and send them to a client or team."), Q.Q_SPEND, Q.Q_LANG])

N("developers", "hash", "Developers", "Shipping bots and mini apps", SELL,
  "Your bot works. Ton'y helps you explain it in human words and plan who should try it first.",
  "Telegram ads for bot and mini app developers", "Built a Telegram bot or mini app? Plan the ad campaign with Ton'y: first users, search keywords, ad text and one card to approve.",
  "You shipped it.<br>Now find users", "Tell Ton'y what your bot or mini app does. It turns features into one clear sentence and plans who should see it first.",
  ["me:Bot that turns voice messages into text", "bot:Who is annoyed by voice messages?", "me:Everyone at work", "bot:Then we start with people who read about work."],
  ("The code was the easy part", "Your bot runs well, and nobody has pressed Start.", [("layers", "Features are not reasons", "\"Fast API and twelve languages\" does not tell people why they need it."), ("search", "Users search for the problem", "They type \"voice to text\", not the name of your bot."), ("eye", "First seconds count", "If the first message is confusing, the click was for nothing.")]),
  ("What Ton'y does for developers", [
      ("Plan by chat", "From feature list to one sentence", "Paste your features. Ton'y asks which one people would miss.", ["One result, clearly described", "Honest questions", "No marketing words needed"], ["me:Summaries, export, 12 languages", "bot:Which one do you use yourself?", "me:The summary", "bot:Then that is the ad."]),
      ("Targeting", "Search words and similar bots", "Get keywords people type and topics where your users already read.", ["Search keywords", "Topics and channels", "Reasons you can question"], ["bot:Search words to test:|voice to text, transcribe, audio notes", "me:Add meeting notes"]),
      ("Dashboard", "See what the ad did", "Follow spend, views, clicks and joins, and compare with your own bot statistics.", ["Campaign results in one place", "Daily briefing if you like", "Reports to export"], ["me:Many clicks, few starts", "bot:Then I would look at the bot's first message."])]),
  ("For people who like to know how it works", "Ton'y explains its suggestions, and you can disagree.", [("chat", "Bot plus mini app", "Ton'y is one itself, and it lives inside Telegram."), ("shield", "No action without you", "A campaign launches only after your approval."), ("sliders", "Three Teles versions", "V1 is fast, V2 is balanced, V3 thinks deepest.")]),
  ["write-a-brief", "targeting", "read-your-dashboard"],
  [("Can I promote a mini app?", "Yes. Tell Ton'y what it does and what people should do first."), ("Does Ton'y have an API?", "This website describes the chat bot and the mini app. For other questions, message @Irugy or @Teiead on Telegram."), Q.Q_LIVE, Q.Q_SPEND, Q.Q_TON])

N("teachers", "book", "Teachers and courses", "Sharing what you know", GROW,
  "Show one small lesson instead of a big promise. Ton'y plans who should see it and when.",
  "Telegram ads for teachers and online courses", "Teach on Telegram? Plan ads for your learning channel or course with Ton'y. Audience, honest text, budget and days in one chat.",
  "Teach more people,<br>one small lesson at a time", "Tell Ton'y what you teach and to whom. It helps you find learners and writes ads that promise only what you can keep.",
  ["me:I teach Turkish to adults", "bot:What are they afraid of?", "me:Grammar", "bot:Then the ad says: one word a day, no tables."],
  ("Learners have heard every promise", "\"Fluent in 30 days\" made them careful. That is good for honest teachers.", [("heart", "Trust comes first", "People choose a teacher, not only a subject."), ("calendar", "Courses have dates", "The ad has to run before the group starts, not after."), ("pen", "Teaching is not advertising", "You explain well. Explaining yourself is different.")]),
  ("What Ton'y does for teachers", [
      ("Ad copy", "Honest and still interesting", "Ton'y writes versions around one small step that learners can take today.", ["No promises about results", "Clear level and time", "Friendly tone"], ["bot:**A.** One Turkish word every morning. With a sentence for lunch.|**B.** Ten minutes of Turkish. No tables.", "me:Both are me!"]),
      ("Targeting", "Beyond the topic education", "Get ideas for places where future learners read today.", ["Travel, career, parenting", "Search words like learn turkish", "Countries and languages"], ["me:Where would you look?", "bot:Travel to Turkey, moving abroad, language learning."]),
      ("Plan by chat", "Plan back from the first lesson", "Say when the course begins and plan the days before it.", ["Days that make sense", "A budget you choose", "What to prepare before it starts"], ["me:The group starts on 20 January", "bot:Then the ads for your channel should start in December.|Let us set the days."])]),
  ("Calm and in your control", "You decide what is said about your teaching.", [("shield", "You approve every word", "The exact text is on the card before anything starts."), ("eye", "It reads your public channel", "So the ad matches the way you teach."), ("bell", "Short daily summary", "Read it between two lessons.")]),
  ["first-campaign", "write-a-brief", "targeting"],
  [("Can I advertise a paid course?", "Yes, if it follows Telegram's ad rules. A channel with small lessons is often the better first step."), ("Can Ton'y promise me students?", "No. Nobody can promise a number of clicks, subscribers or students."), Q.Q_XP, Q.Q_LANG, Q.Q_SPEND])

N("sales-teams", "chart", "Sales teams", "Looking for new contacts", SELL,
  "Bring interested people to a channel or bot before the first call. Ton'y plans who and with which words.",
  "Telegram ads for sales teams", "Use Telegram ads to let interested people find your channel or bot. Ton'y plans the audience, text and budget with your sales team.",
  "Warmer than<br>a cold message", "Nobody enjoys unexpected calls. With Ton'y you plan an ad that lets interested people come to your channel or bot by themselves.",
  ["me:We sell accounting to freelancers", "bot:When do they start looking for you?", "me:Two weeks before taxes are due", "bot:Then that is when the ad should run."],
  ("Lists get old, people get tired", "Writing to strangers takes time and rarely starts a good conversation.", [("users", "The wrong moment", "Most people do not need you today. Some do, and you do not know who."), ("chat", "Nothing to show first", "A useful channel gives people a reason to trust you before they write."), ("chart", "Hard to compare", "You want to see what a campaign cost and what it brought.")]),
  ("What Ton'y does for sales teams", [
      ("Plan by chat", "Start with the customer's day", "Describe a typical customer. Ton'y turns it into an audience and an occasion.", ["A person, not a segment", "Good timing", "One next step"], ["me:Freelance designer, hates paperwork", "bot:The ad should take away one fear, not list ten services."]),
      ("Ad copy", "Useful before it sells", "Texts that offer something people can use at once.", ["Checklists, answers, examples", "No pressure", "Several versions"], ["bot:**A.** Taxes for freelancers, in plain words. One answer a day.", "me:Good. Add India"]),
      ("Reports", "Numbers for the Monday meeting", "Export a campaign report and compare it with your own list of requests.", ["Spend, views, clicks and joins", "Easy to share", "Same format every time"], ["me:What did last week bring?", "bot:Here is the report. The second text was tapped more often."])]),
  ("What it does not do", "Clear limits are part of a good tool.", [("minus", "No mass messages", "Ton'y does not write to strangers for you. It plans ads."), ("minus", "No contact lists", "It does not collect phone numbers or emails."), ("check", "One approval", "A campaign launches only after you approve the preview.")]),
  ["targeting", "write-a-brief", "read-your-dashboard"],
  [("Does Ton'y connect to our CRM?", "No. You can export the campaign report and use it in your own tools."), ("Can the whole team use it?", "Each person uses Ton'y from their own Telegram account. Agree on who approves campaigns."), Q.Q_SPEND, Q.Q_TON, Q.Q_HELP])

N("recruiters", "users", "Recruiters", "Filling an open position", DATE,
  "Write the job for a person, not for a department. Ton'y plans where the right people already read.",
  "Telegram ads for recruiters and job channels", "Hiring or running a job channel? Plan Telegram ads with Ton'y: a clear text, professional audiences, days and budget on one card.",
  "The right person<br>is reading something", "Tell Ton'y about the job or your job channel. It helps you write a clear ad and plan where suitable people may see it.",
  ["me:We need a second designer in Pune", "bot:What will this person do on a normal Tuesday?", "me:Draw app screens and talk to the client", "bot:That goes into the ad."],
  ("Good people do not read job boards", "Many are not looking. They read channels about their work.", [("file", "Posts full of phrases", "\"Dynamic team\" says nothing about the work."), ("calendar", "There is a deadline", "The ad has to run while the position is open."), ("target", "Too many wrong replies", "An unclear ad invites everyone and helps no one.")]),
  ("What Ton'y does for recruiters", [
      ("Ad copy", "Say what the work really is", "Ton'y turns a long job description into one honest sentence.", ["Task, place, kind of work", "No empty phrases", "Fair and neutral words"], ["bot:**A.** Small studio in Pune needs a second designer. Real projects.|**B.** Draw apps people use. Designer, Pune.", "me:A is honest. Good"]),
      ("Targeting", "Professional channels first", "Get suggestions for topics and channels that people in this job may follow.", ["Subject channels", "Search keywords", "Country and language"], ["me:Where do designers read?", "bot:Interface design, freelancing, and city channels from Pune."]),
      ("Campaign preview", "Check days and place", "See the period, the budget and the text on one card, before the job goes out.", ["End date in view", "Edit before approval", "Everything together"], ["me:Applications close on Friday the 15th", "bot:Then the ad ends on the 14th.|The card is updated."])]),
  ("Be fair, be clear", "A good job ad saves time for both sides.", [("heart", "Neutral wording", "Do not limit by age, gender or origin. In many countries it is not allowed."), ("tv", "Job channels welcome", "Grow a channel with vacancies instead of advertising each job."), ("shield", "Telegram reviews ads", "Every ad is checked, and Telegram makes the decision.")]),
  ["write-a-brief", "check-before-approve", "targeting"],
  [("Can Ton'y collect applications?", "No. Let the ad lead to a post, a bot or a contact where people can apply."), ("Should I advertise the job or the channel?", "For one job, the job. If you hire often, a channel with all openings is worth more over time."), Q.Q_XP, Q.Q_SPEND, Q.Q_LIVE])

N("event-organizers", "calendar", "Event organizers", "Filling seats before the day", DATE,
  "What, when, where: three facts in one short ad. Ton'y plans the days backwards from your event.",
  "Telegram ads for events and workshops", "Plan Telegram ads for a concert, workshop or meetup with Ton'y. Text with the three key facts, the right audience and days that fit.",
  "Fill the room<br>before the lights go on", "Tell Ton'y what happens, when and where. It plans the audience and the days, and writes an ad with the facts people need.",
  ["me:Photo walk through old Sharjah, in two weeks", "bot:Who has the most fun there?", "me:Beginners with a phone", "bot:Good. That belongs in the ad."],
  ("The date does not wait", "A channel can be promoted next month. An event cannot.", [("calendar", "Late is too late", "People need time to plan, and Telegram needs time to review."), ("pen", "Too much to say", "Programme, speakers, price, parking. The ad has room for three facts."), ("globe", "People have to come", "The best audience is no use if it lives far away.")]),
  ("What Ton'y does for event organizers", [
      ("Plan by chat", "Count back from the day", "Say when the event is. Plan the start, the end and the preparation from there.", ["Start and end days", "Time for the review", "A budget that fits"], ["me:It is on Friday the 22nd", "bot:Ads from the 12th to the 21st.|Please have the details pinned by the 11th."]),
      ("Ad copy", "What, when, where", "Ton'y puts the important facts first and leaves the rest for the post.", ["Three facts", "One reason to come", "Within 160 characters"], ["bot:**A.** Photo walk in old Sharjah, Friday at 7 in the morning. A phone is enough.", "me:That is the one"]),
      ("Targeting", "People who could really come", "Get suggestions for country, language, city channels and matching topics.", ["Local channels", "The subject itself", "Search words with the city"], ["me:Dubai too?", "bot:Yes, it is close. I would leave out other countries."])]),
  ("From first event to next one", "A channel keeps your guests for the next date.", [("tv", "Promote the channel", "Guests who join will hear about the next event first."), ("bell", "Daily briefing", "See each day how the campaign is going, while you book the chairs."), ("file", "Report for partners", "Export the results and share them with sponsors or your team.")]),
  ["first-campaign", "check-before-approve", "write-a-brief"],
  [("Can Ton'y sell tickets?", "No. Let the ad lead to a post, a bot or a page where people can sign up."), ("How early should we start?", "For a small local event, one to two weeks before is a reasonable start. Leave time for Telegram's review."), ("What if the event is cancelled?", "Contact support right away and tell your guests in the channel. @Irugy and @Teiead can help with the campaign."), Q.Q_SPEND, Q.Q_LIVE])
