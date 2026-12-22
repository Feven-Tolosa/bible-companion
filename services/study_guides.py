"""Bible study guide content.

Content is stored here, separate from Telegram handlers.
Each category contains one or more lessons.
"""


STUDY_CATEGORIES = [
    {
        "id": "life_of_jesus",
        "title": "Life of Jesus Christ",
        "description": "The person, life, and ministry of Jesus.",
        "lessons": [
            {
                "title": "Jesus the Son of God",
                "intro": (
                    "The New Testament presents Jesus as the Son of God who "
                    "came to save sinners. This lesson introduces His identity "
                    "and mission."
                ),
                "objectives": [
                    "Understand Jesus' divine identity.",
                    "See the purpose of His coming.",
                    "Recognize His authority and compassion.",
                ],
                "passages": [
                    "John 1:1-14",
                    "John 3:16",
                    "Mark 10:45",
                    "Matthew 28:18-20",
                ],
                "explanation": (
                    "John 1:1-14 teaches that the Word became flesh and dwelt "
                    "among us, revealing God's glory.\n\n"
                    "John 3:16 shows God's love in giving His only Son.\n\n"
                    "Mark 10:45 states that the Son of Man came to serve and "
                    "give His life as a ransom.\n\n"
                    "Matthew 28:18-20 records Jesus' authority and His command "
                    "to make disciples."
                ),
                "key_lessons": [
                    "Jesus is fully God and fully man.",
                    "His mission was to save and serve.",
                    "He holds all authority in heaven and on earth.",
                ],
                "questions": [
                    "What does John 1:1-14 teach about Jesus?",
                    "How does Mark 10:45 describe His mission?",
                    "What does Jesus' authority mean for believers?",
                ],
                "applications": [
                    "Trust Jesus as Savior and Lord.",
                    "Serve others following His example.",
                    "Share the Gospel with others.",
                ],
                "summary": (
                    "Jesus, the Son of God, came to save and now calls all "
                    "people to follow Him."
                ),
            }
        ],
    },
    {
        "id": "salvation_grace",
        "title": "Salvation and Grace",
        "description": "How God saves through grace and faith.",
        "lessons": [
            {
                "title": "Salvation by Grace",
                "intro": (
                    "Salvation is God's gift. It is received by grace through "
                    "faith in Jesus Christ, not earned by works."
                ),
                "objectives": [
                    "Understand the need for salvation.",
                    "See that grace is unearned.",
                    "Know how to receive salvation.",
                ],
                "passages": [
                    "Romans 3:23",
                    "Romans 6:23",
                    "Ephesians 2:8-9",
                    "Titus 3:5-7",
                ],
                "explanation": (
                    "Romans 3:23 says all have sinned. Romans 6:23 states the "
                    "wages of sin is death, but God's gift is eternal life.\n\n"
                    "Ephesians 2:8-9 makes clear salvation is by grace through "
                    "faith, not by works.\n\n"
                    "Titus 3:5-7 teaches that God saved us by His mercy, not "
                    "by righteous deeds."
                ),
                "key_lessons": [
                    "All people need salvation.",
                    "Grace is God's unearned favor.",
                    "Faith in Christ receives this gift.",
                ],
                "questions": [
                    "Why does everyone need salvation?",
                    "What does grace mean in Ephesians 2:8-9?",
                    "How can a person receive salvation?",
                ],
                "applications": [
                    "Receive God's grace by faith.",
                    "Rest in God's mercy rather than your works.",
                    "Share the message of grace.",
                ],
                "summary": (
                    "God saves by grace through faith in Jesus Christ."
                ),
            }
        ],
    },
    {
        "id": "faith_repentance",
        "title": "Faith and Repentance",
        "description": "Turning to God in faith and repentance.",
        "lessons": [
            {
                "title": "Repentance and Faith",
                "intro": (
                    "The Gospel calls people to repent and believe. Repentance "
                    "and faith are two sides of the same response to God."
                ),
                "objectives": [
                    "Understand repentance as a change of mind and life.",
                    "See faith as trust in Christ.",
                    "Apply both in daily life.",
                ],
                "passages": [
                    "Mark 1:15",
                    "Acts 3:19",
                    "Hebrews 11:1",
                    "Romans 10:9-10",
                ],
                "explanation": (
                    "Mark 1:15 records Jesus' call to repent and believe the "
                    "Gospel.\n\n"
                    "Acts 3:19 urges people to repent and turn to God.\n\n"
                    "Hebrews 11:1 defines faith as confidence in what we hope "
                    "for and assurance of what we do not see.\n\n"
                    "Romans 10:9-10 teaches that confessing Jesus as Lord and "
                    "believing in His resurrection brings salvation."
                ),
                "key_lessons": [
                    "Repentance is a turn from sin to God.",
                    "Faith is trust in Christ alone.",
                    "Both are needed in the Christian life.",
                ],
                "questions": [
                    "What does repentance involve?",
                    "How does Hebrews 11:1 define faith?",
                    "How do repentance and faith work together?",
                ],
                "applications": [
                    "Turn from known sin daily.",
                    "Trust Christ in every circumstance.",
                    "Encourage others to respond to the Gospel.",
                ],
                "summary": (
                    "Repentance and faith together form the response God calls "
                    "for in the Gospel."
                ),
            }
        ],
    },
    {
        "id": "prayer",
        "title": "Prayer",
        "description": "Communicating with God.",
        "lessons": [
            {
                "title": "How to Pray",
                "intro": (
                    "Prayer is speaking with God. Jesus taught His disciples a "
                    "model prayer and encouraged persistent, trusting prayer."
                ),
                "objectives": [
                    "Learn the structure of the Lord's Prayer.",
                    "Understand prayer as relationship.",
                    "Practice regular prayer.",
                ],
                "passages": [
                    "Matthew 6:9-13",
                    "Luke 18:1",
                    "Philippians 4:6-7",
                    "1 Thessalonians 5:17",
                ],
                "explanation": (
                    "Matthew 6:9-13 teaches us to honor God, seek His will, "
                    "ask for needs, and seek forgiveness.\n\n"
                    "Luke 18:1 encourages always praying and not giving up.\n\n"
                    "Philippians 4:6-7 promises God's peace when we pray with "
                    "thanksgiving.\n\n"
                    "1 Thessalonians 5:17 calls us to pray continually."
                ),
                "key_lessons": [
                    "Prayer honors God and seeks His will.",
                    "God invites us to bring our needs.",
                    "Prayer should be continual and thankful.",
                ],
                "questions": [
                    "What priorities does the Lord's Prayer show?",
                    "Why should we pray continually?",
                    "How does prayer bring peace?",
                ],
                "applications": [
                    "Pray daily using the Lord's Prayer.",
                    "Bring worries to God with thanks.",
                    "Set a regular prayer time.",
                ],
                "summary": (
                    "Prayer is a continual, trusting conversation with God."
                ),
            }
        ],
    },
    {
        "id": "holy_spirit",
        "title": "The Holy Spirit",
        "description": "The person and work of the Holy Spirit.",
        "lessons": [
            {
                "title": "The Holy Spirit's Work",
                "intro": (
                    "The Holy Spirit is God's presence with believers. He "
                    "convicts, guides, and empowers."
                ),
                "objectives": [
                    "Understand the Holy Spirit as a person.",
                    "See His work in salvation and growth.",
                    "Depend on His guidance.",
                ],
                "passages": [
                    "John 14:16-17",
                    "John 16:8",
                    "Acts 1:8",
                    "Galatians 5:22-23",
                ],
                "explanation": (
                    "John 14:16-17 promises the Spirit of truth who dwells with "
                    "believers.\n\n"
                    "John 16:8 says the Spirit convicts the world of sin, "
                    "righteousness, and judgment.\n\n"
                    "Acts 1:8 promises power to witness through the Spirit.\n\n"
                    "Galatians 5:22-23 lists the fruit the Spirit produces."
                ),
                "key_lessons": [
                    "The Spirit is God's presence with us.",
                    "He convicts and guides.",
                    "He empowers and produces fruit.",
                ],
                "questions": [
                    "What did Jesus promise about the Spirit?",
                    "How does the Spirit help believers?",
                    "What fruit does He produce?",
                ],
                "applications": [
                    "Ask the Spirit for guidance daily.",
                    "Rely on His power to witness.",
                    "Cultivate the fruit He produces.",
                ],
                "summary": (
                    "The Holy Spirit lives in believers, guiding and empowering "
                    "them."
                ),
            }
        ],
    },
    {
        "id": "ten_commandments",
        "title": "The Ten Commandments",
        "description": "God's moral law given to Israel.",
        "lessons": [
            {
                "title": "The Ten Commandments",
                "intro": (
                    "God gave the Ten Commandments to Israel. They reveal His "
                    "character and guide His people in loving God and others."
                ),
                "objectives": [
                    "Know the two tables of the law.",
                    "Understand their purpose.",
                    "Apply them today.",
                ],
                "passages": [
                    "Exodus 20:1-17",
                    "Deuteronomy 5:6-21",
                    "Matthew 22:37-40",
                    "Romans 13:8-10",
                ],
                "explanation": (
                    "Exodus 20:1-17 gives the Ten Commandments: duties to God "
                    "and duties to people.\n\n"
                    "Deuteronomy 5:6-21 repeats them for a new generation.\n\n"
                    "Matthew 22:37-40 summarizes them as loving God and "
                    "loving neighbor.\n\n"
                    "Romans 13:8-10 shows that love fulfills the law."
                ),
                "key_lessons": [
                    "The law reveals God's holy character.",
                    "Love for God and neighbor sums up the law.",
                    "The law guides grateful obedience.",
                ],
                "questions": [
                    "How do the commandments divide?",
                    "How did Jesus summarize the law?",
                    "How does love fulfill the law?",
                ],
                "applications": [
                    "Examine your life by God's standards.",
                    "Love God and your neighbor.",
                    "Obey God with gratitude.",
                ],
                "summary": (
                    "The Ten Commandments teach love for God and love for "
                    "neighbor."
                ),
            }
        ],
    },
    {
        "id": "fruit_spirit",
        "title": "Fruit of the Spirit",
        "description": "Christlike character produced by the Spirit.",
        "lessons": [
            {
                "title": "The Fruit of the Spirit",
                "intro": (
                    "The Holy Spirit produces character in believers. "
                    "Galatians lists nine fruits that mark a Christlike life."
                ),
                "objectives": [
                    "List the nine fruits.",
                    "Understand their source.",
                    "Practice one fruit daily.",
                ],
                "passages": [
                    "Galatians 5:22-23",
                    "John 15:4-5",
                    "Colossians 3:12-14",
                    "2 Peter 1:5-7",
                ],
                "explanation": (
                    "Galatians 5:22-23 lists love, joy, peace, patience, "
                    "kindness, goodness, faithfulness, gentleness, and "
                    "self-control.\n\n"
                    "John 15:4-5 teaches that fruit comes from abiding in "
                    "Christ.\n\n"
                    "Colossians 3:12-14 calls believers to put on compassion, "
                    "kindness, humility, gentleness, patience, and love.\n\n"
                    "2 Peter 1:5-7 urges adding virtues to faith."
                ),
                "key_lessons": [
                    "Character is produced by the Spirit.",
                    "Abiding in Christ is essential.",
                    "Love binds all virtues together.",
                ],
                "questions": [
                    "Which fruit do you need most?",
                    "What does it mean to abide in Christ?",
                    "How can you show kindness today?",
                ],
                "applications": [
                    "Focus on one fruit this week.",
                    "Spend time in prayer and Scripture.",
                    "Show love to someone in need.",
                ],
                "summary": (
                    "The Spirit produces Christlike character in believers who "
                    "abide in Jesus."
                ),
            }
        ],
    },
    {
        "id": "christian_living",
        "title": "Christian Living",
        "description": "Daily life as a follower of Christ.",
        "lessons": [
            {
                "title": "Living for Christ",
                "intro": (
                    "Christian living means following Jesus in everyday life. "
                    "It involves obedience, witness, and love."
                ),
                "objectives": [
                    "Understand discipleship.",
                    "See the call to witness.",
                    "Apply faith in daily life.",
                ],
                "passages": [
                    "Luke 9:23",
                    "Romans 12:1-2",
                    "Matthew 5:16",
                    "Colossians 3:17",
                ],
                "explanation": (
                    "Luke 9:23 calls followers to deny themselves, take up "
                    "their cross, and follow Jesus.\n\n"
                    "Romans 12:1-2 urges offering our bodies as living "
                    "sacrifices and renewing our minds.\n\n"
                    "Matthew 5:16 calls believers to let their light shine.\n\n"
                    "Colossians 3:17 says to do everything in the name of the "
                    "Lord Jesus."
                ),
                "key_lessons": [
                    "Discipleship costs everything.",
                    "Our lives should reflect Christ.",
                    "All we do should honor Jesus.",
                ],
                "questions": [
                    "What does taking up your cross mean?",
                    "How can you let your light shine?",
                    "How does Colossians 3:17 shape daily life?",
                ],
                "applications": [
                    "Commit to daily discipleship.",
                    "Serve others in Jesus' name.",
                    "Honor Christ in work and relationships.",
                ],
                "summary": (
                    "Christian living is following Jesus daily in obedience, "
                    "witness, and love."
                ),
            }
        ],
    },
]


def get_category(index):
    if 0 <= index < len(STUDY_CATEGORIES):
        return STUDY_CATEGORIES[index]
    return None


def get_lesson(cat_index, les_index):
    category = get_category(cat_index)
    if category is None:
        return None
    lessons = category["lessons"]
    if 0 <= les_index < len(lessons):
        return lessons[les_index]
    return None