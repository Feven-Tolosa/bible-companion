"""Christian history resources.

Content is stored here, separate from Telegram handlers.
"""


HISTORY_CATEGORIES = [
    {
        "id": "early_christianity",
        "title": "Early Christianity",
        "description": "The first centuries of the Christian movement.",
        "articles": [
            {
                "title": "The Birth of Christianity",
                "period": "1st century AD",
                "intro": (
                    "Christianity began with the life, death, and "
                    "resurrection of Jesus Christ in the Roman province of "
                    "Judea."
                ),
                "background": (
                    "Jesus of Nazareth preached and gathered disciples. "
                    "After His crucifixion, His followers reported His "
                    "resurrection. The movement spread from Jerusalem."
                ),
                "people": ["Jesus of Nazareth", "Peter", "Paul", "James"],
                "events": [
                    "Crucifixion of Jesus (around AD 30-33).",
                    "Pentecost and the birth of the church (Acts 2).",
                    "Spread of the Gospel through apostolic missions.",
                ],
                "significance": (
                    "This period established the core message of the Gospel "
                    "and the church's mission to all nations."
                ),
                "lessons": [
                    "The Gospel centers on Jesus Christ.",
                    "The Holy Spirit empowered the early church.",
                    "Persecution did not stop the spread of the faith.",
                ],
                "references": ["Acts 1-2", "Acts 9", "1 Corinthians 15:3-8"],
                "sources": [
                    "The New Testament (Acts, Epistles).",
                    "Eusebius, Ecclesiastical History (4th century).",
                ],
            }
        ],
    },
    {
        "id": "apostles",
        "title": "History of the Apostles",
        "description": "The apostolic age and the first churches.",
        "articles": [
            {
                "title": "The Apostolic Age",
                "period": "AD 30-100",
                "intro": (
                    "The apostolic age covers the time when the original "
                    "apostles led the church and the New Testament was "
                    "written."
                ),
                "background": (
                    "The apostles preached, planted churches, and appointed "
                    "leaders. Letters guided and corrected believing "
                    "communities."
                ),
                "people": ["Peter", "Paul", "John", "James"],
                "events": [
                    "Council of Jerusalem (Acts 15).",
                    "Missionary journeys of Paul.",
                    "Writing of the New Testament letters.",
                ],
                "significance": (
                    "The apostolic writings became the foundation of "
                    "Christian doctrine and church life."
                ),
                "lessons": [
                    "The church is built on apostolic teaching.",
                    "Unity and truth matter.",
                    "Mission is central to the church.",
                ],
                "references": ["Acts 15", "Galatians 1-2", "Ephesians 2:20"],
                "sources": ["The New Testament.", "Early church writings."],
            }
        ],
    },
    {
        "id": "church_fathers",
        "title": "Early Church Fathers",
        "description": "Early Christian writers and leaders.",
        "articles": [
            {
                "title": "The Apostolic Fathers",
                "period": "Late 1st to early 2nd century",
                "intro": (
                    "The Apostolic Fathers were early Christian leaders close "
                    "to the apostles. Their writings help us understand early "
                    "church life."
                ),
                "background": (
                    "Figures such as Clement of Rome, Ignatius of Antioch, "
                    "and Polycarp wrote letters encouraging faithfulness under "
                    "persecution and unity in the church."
                ),
                "people": [
                    "Clement of Rome",
                    "Ignatius of Antioch",
                    "Polycarp of Smyrna",
                ],
                "events": [
                    "Letters to churches facing persecution.",
                    "Development of church leadership structures.",
                ],
                "significance": (
                    "Their writings show continuity with apostolic teaching "
                    "and the challenges of the early church."
                ),
                "lessons": [
                    "Faithfulness matters under pressure.",
                    "Church unity is important.",
                    "Leadership serves the community.",
                ],
                "references": [
                    "1 Clement",
                    "Letters of Ignatius",
                    "Martyrdom of Polycarp",
                ],
                "sources": ["Apostolic Fathers texts (translated)."],
            }
        ],
    },
    {
        "id": "reformation",
        "title": "Protestant Reformation",
        "description": "The 16th-century reform movement.",
        "articles": [
            {
                "title": "The Protestant Reformation",
                "period": "16th century",
                "intro": (
                    "The Protestant Reformation called the church back to "
                    "Scripture and emphasized salvation by grace through faith."
                ),
                "background": (
                    "Concerns about church practice and doctrine led to "
                    "reform. Martin Luther's Ninety-Five Theses (1517) "
                    "sparked debate. Other reformers followed."
                ),
                "people": ["Martin Luther", "John Calvin", "Ulrich Zwingli"],
                "events": [
                    "Ninety-Five Theses (1517).",
                    "Diet of Worms (1521).",
                    "Translation of the Bible into vernacular languages.",
                ],
                "significance": (
                    "The Reformation reshaped Western Christianity and "
                    "emphasized Scripture and grace."
                ),
                "lessons": [
                    "Scripture is the final authority.",
                    "Salvation is by grace through faith.",
                    "Reform requires courage and humility.",
                ],
                "references": [
                    "Romans 1:17",
                    "Ephesians 2:8-9",
                    "2 Timothy 3:16",
                ],
                "sources": ["Luther's writings.", "Historical records."],
            }
        ],
    },
    {
        "id": "ethiopia",
        "title": "Christianity in Ethiopia",
        "description": "The history of Christianity in Ethiopia.",
        "articles": [
            {
                "title": "Christianity in Ethiopia",
                "period": "4th century onward",
                "intro": (
                    "Ethiopia has one of the oldest Christian traditions in "
                    "the world."
                ),
                "background": (
                    "According to Ethiopian tradition, Frumentius helped "
                    "bring Christianity to Aksum. King Ezana's conversion is "
                    "documented by inscriptions."
                ),
                "people": ["King Ezana", "Frumentius (Abba Salama)"],
                "events": [
                    "Conversion of King Ezana (4th century).",
                    "Development of the Ethiopian Orthodox Church.",
                    "Preservation of ancient manuscripts and traditions.",
                ],
                "significance": (
                    "Ethiopia became a center of ancient Christianity with "
                    "unique traditions and texts."
                ),
                "lessons": [
                    "Christianity spread beyond the Roman world.",
                    "Local traditions shape church life.",
                    "History and tradition should be studied carefully.",
                ],
                "references": ["Acts 8:26-40 (Ethiopian eunuch)."],
                "sources": [
                    "Aksumite inscriptions.",
                    "Ethiopian church traditions.",
                    "Historical studies.",
                ],
            }
        ],
    },
    {
        "id": "events",
        "title": "Important Christian Historical Events",
        "description": "Key events in Christian history.",
        "articles": [
            {
                "title": "Major Historical Events",
                "period": "1st to 16th century",
                "intro": (
                    "This article lists major events in Christian history. "
                    "Dates are approximate."
                ),
                "background": (
                    "Christianity began in the 1st century and spread across "
                    "the Roman Empire. Councils defined doctrine. The "
                    "Reformation reshaped the church."
                ),
                "people": [],
                "events": [
                    "AD 30-33: Crucifixion and resurrection of Jesus.",
                    "AD 313: Edict of Milan (religious tolerance).",
                    "AD 325: Council of Nicaea.",
                    "AD 451: Council of Chalcedon.",
                    "AD 1517: Ninety-Five Theses.",
                ],
                "significance": (
                    "These events shaped the development of Christianity "
                    "across centuries and cultures."
                ),
                "lessons": [
                    "The church has a long and varied history.",
                    "Doctrine developed through councils.",
                    "Reform has shaped the modern church.",
                ],
                "references": [],
                "sources": ["General church history references."],
            }
        ],
    },
    {
        "id": "figures",
        "title": "Important Christian Historical Figures",
        "description": "Key leaders in church history.",
        "articles": [
            {
                "title": "Augustine of Hippo",
                "period": "AD 354-430",
                "intro": (
                    "Augustine was a bishop and theologian whose writings "
                    "shaped Western Christianity."
                ),
                "background": (
                    "Augustine served as bishop of Hippo. He wrote "
                    "extensively on grace, the church, and the Christian "
                    "life."
                ),
                "people": ["Augustine of Hippo"],
                "events": [
                    "Conversion to Christianity (AD 386).",
                    "Bishop of Hippo (AD 395).",
                    "Writing of Confessions and City of God.",
                ],
                "significance": (
                    "Augustine's theology of grace influenced the "
                    "Reformation and beyond."
                ),
                "lessons": [
                    "Grace transforms lives.",
                    "Theology serves the church.",
                    "God's grace is central to salvation.",
                ],
                "references": ["Romans 9", "Ephesians 2:8-9"],
                "sources": ["Augustine's Confessions.", "City of God."],
            }
        ],
    },
]


def get_category(index):
    if 0 <= index < len(HISTORY_CATEGORIES):
        return HISTORY_CATEGORIES[index]
    return None


def get_article(cat_index, art_index):
    category = get_category(cat_index)
    if category is None:
        return None
    articles = category["articles"]
    if 0 <= art_index < len(articles):
        return articles[art_index]
    return None