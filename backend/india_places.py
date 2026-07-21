"""
Curated database of famous Indian tourist destinations.
Each entry has accurate name, city, state, category, description, coordinates, and image.
Covers monuments, temples, forts, palaces, hill stations, beaches, national parks,
caves, waterfalls, lakes, modern attractions, and entertainment centers across India.
"""

INDIA_PLACES = [
    # ========== UNESCO WORLD HERITAGE MONUMENTS ==========
    {
        "id": "india_taj_mahal",
        "name": "Taj Mahal",
        "city": "Agra", "state": "Uttar Pradesh",
        "category": "Monument",
        "description": "The Taj Mahal is an ivory-white marble mausoleum on the right bank of the Yamuna river, commissioned in 1632 by Mughal emperor Shah Jahan to house the tomb of his beloved wife Mumtaz Mahal. A UNESCO World Heritage Site and one of the New Seven Wonders of the World, it took 22 years and 20,000 artisans to complete. Its perfect symmetry, intricate marble inlay work (pietra dura), and shifting hues at different times of day make it one of the most iconic buildings in the world.",
        "lat": 27.1751, "lng": 78.0421, "rating": 4.6,
        "image": "https://images.pexels.com/photos/16497359/pexels-photo-16497359.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_red_fort",
        "name": "Red Fort (Lal Qila)",
        "city": "Delhi", "state": "Delhi",
        "category": "Monument",
        "description": "The Red Fort, or Lal Qila, is a historic fort in Old Delhi that served as the main residence of the Mughal emperors for nearly 200 years, from 1648 until 1857. Built by Shah Jahan when he moved the capital from Agra to Delhi, its massive red sandstone walls stretch for 2.4 km and enclose lavish palaces, ornate mosques, and manicured gardens. The Prime Minister of India hoists the national flag here every Independence Day.",
        "lat": 28.6562, "lng": 77.2410, "rating": 4.5,
        "image": "https://images.pexels.com/photos/17197070/pexels-photo-17197070.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_qutub_minar",
        "name": "Qutub Minar",
        "city": "Delhi", "state": "Delhi",
        "category": "Monument",
        "description": "The Qutub Minar is a 73-metre tall minaret, the tallest brick minaret in the world, built in 1193 by Qutb ud-Din Aibak, founder of the Delhi Sultanate. Located in the Mehrauli area of Delhi, this UNESCO World Heritage Site is inscribed with verses from the Quran and features five distinct storeys, each with a projecting balcony. The complex also contains the Iron Pillar of Delhi, famous for its rust-resistant composition.",
        "lat": 28.5245, "lng": 77.1855, "rating": 4.5,
        "image": "https://images.pexels.com/photos/12980775/pexels-photo-12980775.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_humayun_tomb",
        "name": "Humayun's Tomb",
        "city": "Delhi", "state": "Delhi",
        "category": "Monument",
        "description": "Humayun's Tomb is the tomb of Mughal Emperor Humayun, commissioned by his widow Empress Bega Begum in 1558 and designed by Persian architect Mirak Mirza Ghiyas. It was the first garden-tomb on the Indian subcontinent and inspired several major architectural innovations, culminating in the construction of the Taj Mahal. A UNESCO World Heritage Site, it is surrounded by the classical Charbagh (four-quartered) Persian garden.",
        "lat": 28.5933, "lng": 77.2507, "rating": 4.6,
        "image": "https://images.pexels.com/photos/19664458/pexels-photo-19664458.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_ajanta_caves",
        "name": "Ajanta Caves",
        "city": "Aurangabad", "state": "Maharashtra",
        "category": "Cave/Heritage",
        "description": "The Ajanta Caves are 30 rock-cut Buddhist cave monuments dating from the 2nd century BCE to about 480 CE, located near Aurangabad in Maharashtra. A UNESCO World Heritage Site, these caves include paintings and sculptures described as among the finest surviving examples of ancient Indian art, particularly expressive paintings that present emotion through gesture, pose, and form. They were rediscovered by a British officer in 1819 during a tiger hunt.",
        "lat": 20.5519, "lng": 75.7033, "rating": 4.6,
        "image": "https://images.pexels.com/photos/17827485/pexels-photo-17827485.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_ellora_caves",
        "name": "Ellora Caves",
        "city": "Aurangabad", "state": "Maharashtra",
        "category": "Cave/Heritage",
        "description": "The Ellora Caves are one of the largest rock-cut Hindu temple cave complexes in the world, featuring artwork dating from 600–1000 CE. A UNESCO World Heritage Site, Ellora has 100+ caves, out of which 34 are open to public — 17 Hindu, 12 Buddhist and 5 Jain. The Kailasa Temple (Cave 16) is the largest single monolithic rock excavation in the world, carved top-down from a single rock.",
        "lat": 20.0263, "lng": 75.1793, "rating": 4.7,
        "image": "https://images.pexels.com/photos/14842809/pexels-photo-14842809.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_konark_sun_temple",
        "name": "Konark Sun Temple",
        "city": "Konark", "state": "Odisha",
        "category": "Temple",
        "description": "The Konark Sun Temple is a 13th-century CE Sun temple built by King Narasimhadeva I in the shape of a colossal chariot with 24 elaborately carved stone wheels, pulled by seven stone horses. Dedicated to the Sun God Surya, this UNESCO World Heritage Site is one of India's most famous temples and is featured on the ₹10 currency note. Also known as the Black Pagoda by European sailors.",
        "lat": 19.8876, "lng": 86.0945, "rating": 4.6,
        "image": "https://images.pexels.com/photos/16637869/pexels-photo-16637869.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_khajuraho",
        "name": "Khajuraho Temples",
        "city": "Khajuraho", "state": "Madhya Pradesh",
        "category": "Temple",
        "description": "The Khajuraho Group of Monuments are a group of Hindu and Jain temples built between 950 and 1050 CE by the Chandela dynasty. Famous for their nagara-style architectural symbolism and erotic sculptures, only about 25 of the original 85 temples survive today. A UNESCO World Heritage Site, the temples are celebrated for their intricate carvings depicting everyday life, spirituality, and love.",
        "lat": 24.8318, "lng": 79.9199, "rating": 4.5,
        "image": "https://images.pexels.com/photos/16637871/pexels-photo-16637871.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_hampi",
        "name": "Hampi",
        "city": "Hampi", "state": "Karnataka",
        "category": "Heritage",
        "description": "Hampi is an ancient village and UNESCO World Heritage Site in Karnataka, once the capital of the Vijayanagara Empire in the 14th century — at its peak, one of the richest cities in the world. Sprawling over 4,100 hectares, Hampi features over 1,600 surviving remains including forts, riverside features, royal complexes, sacred bath tanks, and temples. The Virupaksha Temple and Vitthala Temple with its iconic stone chariot are highlights.",
        "lat": 15.3350, "lng": 76.4600, "rating": 4.7,
        "image": "https://images.pexels.com/photos/16811060/pexels-photo-16811060.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_sanchi_stupa",
        "name": "Sanchi Stupa",
        "city": "Sanchi", "state": "Madhya Pradesh",
        "category": "Heritage",
        "description": "The Great Stupa at Sanchi is one of the oldest stone structures in India and an important monument of Indian architecture, originally commissioned by Emperor Ashoka in the 3rd century BCE. This UNESCO World Heritage Site houses relics of the Buddha and features four intricately carved gateways (toranas) depicting scenes from the Buddha's life and Jataka tales.",
        "lat": 23.4795, "lng": 77.7396, "rating": 4.5,
        "image": "https://images.pexels.com/photos/18093140/pexels-photo-18093140.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_mahabalipuram",
        "name": "Mahabalipuram (Mamallapuram)",
        "city": "Mahabalipuram", "state": "Tamil Nadu",
        "category": "Heritage",
        "description": "Mahabalipuram, also known as Mamallapuram, is a UNESCO World Heritage Site featuring a group of 7th and 8th-century rock-cut Hindu monuments built by the Pallava dynasty. Famous for the Shore Temple, Five Rathas (chariots), Arjuna's Penance (one of the largest bas-reliefs in the world), and Krishna's Butter Ball — a giant balancing rock. Located on the Bay of Bengal coast, 60 km south of Chennai.",
        "lat": 12.6269, "lng": 80.1927, "rating": 4.5,
        "image": "https://images.pexels.com/photos/33116013/pexels-photo-33116013.jpeg?auto=compress&cs=tinysrgb&w=940"
    },

    # ========== ICONIC CITIES & MONUMENTS ==========
    {
        "id": "india_india_gate",
        "name": "India Gate",
        "city": "New Delhi", "state": "Delhi",
        "category": "Monument",
        "description": "India Gate is a 42-metre-high war memorial designed by Sir Edwin Lutyens, dedicated to the 84,000 Indian soldiers who died in World War I and the Third Anglo-Afghan War. Located astride the Rajpath, its inspiration was the Arc de Triomphe in Paris. Beneath it burns the Amar Jawan Jyoti (Flame of the Immortal Soldier). The surrounding lawns are a popular evening picnic spot.",
        "lat": 28.6129, "lng": 77.2295, "rating": 4.6,
        "image": "https://images.pexels.com/photos/13715020/pexels-photo-13715020.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_gateway_of_india",
        "name": "Gateway of India",
        "city": "Mumbai", "state": "Maharashtra",
        "category": "Monument",
        "description": "The Gateway of India is a 26-metre-tall arch monument built during the 20th century in Mumbai, overlooking the Arabian Sea. It was built to commemorate the landing of King George V and Queen Mary at Apollo Bunder on their visit to India in 1911. Combining Indo-Saracenic architecture with Muslim styles, it was the ceremonial entrance to India for viceroys and governors and is a symbol of Mumbai.",
        "lat": 18.9220, "lng": 72.8347, "rating": 4.5,
        "image": "https://images.pexels.com/photos/17434765/pexels-photo-17434765.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_charminar",
        "name": "Charminar",
        "city": "Hyderabad", "state": "Telangana",
        "category": "Monument",
        "description": "The Charminar, meaning 'Four Minarets', is a 16th-century monument built in 1591 by Muhammad Quli Qutb Shah to commemorate the end of a plague in Hyderabad. This iconic square-shaped structure has four grand arches and four minarets rising 48.7 metres, each with a spiral staircase of 149 steps. Surrounded by the bustling Laad Bazaar famous for bangles, pearls, and Hyderabadi biryani.",
        "lat": 17.3616, "lng": 78.4747, "rating": 4.4,
        "image": "https://images.pexels.com/photos/19824064/pexels-photo-19824064.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_victoria_memorial",
        "name": "Victoria Memorial",
        "city": "Kolkata", "state": "West Bengal",
        "category": "Monument",
        "description": "The Victoria Memorial is a large marble building built between 1906 and 1921, dedicated to the memory of Queen Victoria. Now a museum under the Ministry of Culture, it holds one of the largest collections of Victorian-era artifacts in India, including paintings, sculptures, weapons, and manuscripts. Its Italian Renaissance-Mughal design with a central dome, terraces, and surrounding gardens is a highlight of Kolkata.",
        "lat": 22.5448, "lng": 88.3426, "rating": 4.5,
        "image": "https://images.pexels.com/photos/11667135/pexels-photo-11667135.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_hawa_mahal",
        "name": "Hawa Mahal",
        "city": "Jaipur", "state": "Rajasthan",
        "category": "Palace",
        "description": "Hawa Mahal, the 'Palace of Winds', is a five-storey palace built in 1799 by Maharaja Sawai Pratap Singh in pink and red sandstone. Its unique honeycomb façade with 953 small windows (jharokhas) decorated with intricate latticework was designed so royal ladies could observe street festivals while unseen from outside. A cultural and architectural heritage of Jaipur, part of the UNESCO-listed walled city.",
        "lat": 26.9239, "lng": 75.8267, "rating": 4.4,
        "image": "https://images.pexels.com/photos/3581916/pexels-photo-3581916.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_amber_fort",
        "name": "Amber Fort (Amer Fort)",
        "city": "Jaipur", "state": "Rajasthan",
        "category": "Fort",
        "description": "Amber Fort, also known as Amer Fort, is a hilltop fort located in Amer, 11 km from Jaipur. Built by Raja Man Singh in 1592 with additions by successive rulers, it is constructed of red sandstone and marble. The fort features artistic Hindu-style elements including the stunning Sheesh Mahal (Mirror Palace), Diwan-e-Aam, Diwan-e-Khas, and Sukh Niwas. Best explored via jeep ride or the traditional elephant ride up the hill.",
        "lat": 26.9855, "lng": 75.8513, "rating": 4.6,
        "image": "https://images.pexels.com/photos/3581915/pexels-photo-3581915.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_city_palace_jaipur",
        "name": "City Palace, Jaipur",
        "city": "Jaipur", "state": "Rajasthan",
        "category": "Palace",
        "description": "The City Palace in Jaipur is a palace complex that was the ceremonial and administrative seat of the Maharaja of Jaipur. Built between 1729 and 1732 by Maharaja Sawai Jai Singh II, the founder of Jaipur, it features Rajput, Mughal, and European architectural styles. Highlights include the Chandra Mahal, Mubarak Mahal, Diwan-i-Khas with the world's largest silver vessels, and the four ornately decorated Pritam Niwas Chowk gates representing four seasons.",
        "lat": 26.9258, "lng": 75.8237, "rating": 4.5,
        "image": "https://images.pexels.com/photos/2413613/pexels-photo-2413613.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_jantar_mantar",
        "name": "Jantar Mantar",
        "city": "Jaipur", "state": "Rajasthan",
        "category": "Heritage",
        "description": "Jantar Mantar in Jaipur is a UNESCO World Heritage Site featuring a collection of 19 astronomical instruments built by Rajput king Sawai Jai Singh II in 1734. It includes the world's largest stone sundial (Samrat Yantra) that measures time accurate to 2 seconds. The site was built for measuring time, predicting eclipses, tracking stars, and determining celestial altitudes.",
        "lat": 26.9247, "lng": 75.8244, "rating": 4.3,
        "image": "https://images.pexels.com/photos/3581920/pexels-photo-3581920.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_mehrangarh_fort",
        "name": "Mehrangarh Fort",
        "city": "Jodhpur", "state": "Rajasthan",
        "category": "Fort",
        "description": "Mehrangarh Fort is one of the largest and most impressive forts in India, located 400 feet above Jodhpur on a rocky hill. Built around 1459 by Rao Jodha, the founder of Jodhpur, its massive walls are up to 36 metres high and 21 metres wide. The fort houses several palaces (Moti Mahal, Phool Mahal, Sheesh Mahal), a well-curated museum, and offers a stunning panoramic view of Jodhpur's Blue City.",
        "lat": 26.2977, "lng": 73.0189, "rating": 4.7,
        "image": "https://images.pexels.com/photos/3581926/pexels-photo-3581926.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_umaid_bhawan",
        "name": "Umaid Bhawan Palace",
        "city": "Jodhpur", "state": "Rajasthan",
        "category": "Palace",
        "description": "Umaid Bhawan Palace, one of the world's largest private residences, was built between 1928 and 1943 by Maharaja Umaid Singh. Named after him, the palace has 347 rooms and is divided into three functional parts — the royal family's residence, a luxury Taj Palace hotel (rated among the world's best), and a museum. The blend of Rajput, Oriental, and Art Deco architectural styles makes it unique.",
        "lat": 26.2725, "lng": 73.0468, "rating": 4.6,
        "image": "https://images.pexels.com/photos/3573382/pexels-photo-3573382.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_city_palace_udaipur",
        "name": "City Palace, Udaipur",
        "city": "Udaipur", "state": "Rajasthan",
        "category": "Palace",
        "description": "The City Palace of Udaipur is a majestic palace complex built over a period of nearly 400 years, with contributions from various rulers of the Mewar dynasty starting from Maharana Udai Singh II. Perched on the banks of Lake Pichola, it is the largest palace complex in Rajasthan, comprising 11 palaces, courtyards, and gardens with stunning views. Features include Mor Chowk (Peacock Courtyard), Manek Mahal, Sheesh Mahal, and the Crystal Gallery.",
        "lat": 24.5760, "lng": 73.6836, "rating": 4.6,
        "image": "https://images.pexels.com/photos/3573384/pexels-photo-3573384.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_lake_palace",
        "name": "Lake Palace (Jag Niwas)",
        "city": "Udaipur", "state": "Rajasthan",
        "category": "Palace",
        "description": "The Lake Palace, formerly known as Jag Niwas, is a former royal summer palace and current luxury hotel operated by Taj Hotels. Built between 1743 and 1746 by Maharana Jagat Singh II, it appears to float on Lake Pichola with its white marble walls seemingly rising from the water. Featured in the James Bond film Octopussy, it is accessible only by boat from the Bansi Ghat.",
        "lat": 24.5757, "lng": 73.6803, "rating": 4.7,
        "image": "https://images.pexels.com/photos/3573385/pexels-photo-3573385.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_jaisalmer_fort",
        "name": "Jaisalmer Fort (Sonar Quila)",
        "city": "Jaisalmer", "state": "Rajasthan",
        "category": "Fort",
        "description": "Jaisalmer Fort, known as Sonar Quila or the 'Golden Fort', is one of the largest fully preserved fortified cities in the world and a UNESCO World Heritage Site. Built in 1156 CE by Rawal Jaisal, its yellow sandstone walls take on a golden hue at sunset, blending into the surrounding Thar Desert. About one-fourth of Jaisalmer's population still lives inside the fort — a rare 'living fort'.",
        "lat": 26.9124, "lng": 70.9127, "rating": 4.6,
        "image": "https://images.pexels.com/photos/3573387/pexels-photo-3573387.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_chittorgarh",
        "name": "Chittorgarh Fort",
        "city": "Chittorgarh", "state": "Rajasthan",
        "category": "Fort",
        "description": "Chittorgarh Fort is the largest fort in India, sprawling over 700 acres atop a 180-metre hill. This UNESCO World Heritage Site was the capital of Mewar and site of three famous jauhars (mass self-immolations) by Rajput women when facing certain defeat. Iconic structures inside include the Vijay Stambh (Tower of Victory) built in 1448 and the Kirti Stambh (Tower of Fame). Central to Rajput heritage.",
        "lat": 24.8887, "lng": 74.6467, "rating": 4.5,
        "image": "https://images.pexels.com/photos/3573388/pexels-photo-3573388.jpeg?auto=compress&cs=tinysrgb&w=940"
    },

    # ========== TEMPLES ==========
    {
        "id": "india_golden_temple",
        "name": "Golden Temple (Harmandir Sahib)",
        "city": "Amritsar", "state": "Punjab",
        "category": "Temple",
        "description": "The Golden Temple, or Harmandir Sahib, is the holiest gurdwara of Sikhism located in Amritsar. Built by the fourth Sikh Guru, Guru Ram Das, and completed by Guru Arjan, its upper floors are covered with 750 kg of pure gold leaf. The temple sits in the middle of the Amrit Sarovar (holy pool) and is open to all people regardless of religion. Its langar (community kitchen) serves free vegetarian meals to over 100,000 people daily.",
        "lat": 31.6200, "lng": 74.8765, "rating": 4.8,
        "image": "https://images.pexels.com/photos/1637071/pexels-photo-1637071.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_kashi_vishwanath",
        "name": "Kashi Vishwanath Temple",
        "city": "Varanasi", "state": "Uttar Pradesh",
        "category": "Temple",
        "description": "Kashi Vishwanath Temple is one of the most famous Hindu temples dedicated to Lord Shiva, located in Varanasi on the western bank of the Ganges. It is one of the twelve Jyotirlingas — the holiest of Shiva temples. The main temple was destroyed and rebuilt multiple times; the current structure was built by Maharani Ahilyabai Holkar in 1780. The temple's 800 kg gold-plated dome was gifted by Maharaja Ranjit Singh in 1839.",
        "lat": 25.3109, "lng": 83.0107, "rating": 4.7,
        "image": "https://images.pexels.com/photos/13873620/pexels-photo-13873620.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_tirupati",
        "name": "Sri Venkateswara Temple, Tirupati",
        "city": "Tirupati", "state": "Andhra Pradesh",
        "category": "Temple",
        "description": "The Sri Venkateswara Temple at Tirumala, near Tirupati, is dedicated to Lord Venkateswara (a form of Vishnu). Situated in the Tirumala hills at 3,200 feet elevation, it is the richest and most visited religious shrine in the world, drawing 50,000-100,000 devotees daily and up to 500,000 during festivals. The temple's Ananda Nilayam (main sanctum) has a gold-plated dome. The famous Tirupati laddu prasadam has a Geographical Indication tag.",
        "lat": 13.6833, "lng": 79.3474, "rating": 4.8,
        "image": "https://images.pexels.com/photos/16497359/pexels-photo-16497359.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_meenakshi_temple",
        "name": "Meenakshi Amman Temple",
        "city": "Madurai", "state": "Tamil Nadu",
        "category": "Temple",
        "description": "Meenakshi Amman Temple is a historic Hindu temple dedicated to goddess Meenakshi (Parvati) and her consort Sundareswarar (Shiva), located in Madurai. Its history dates back over 2,500 years. The current structure was largely built between 1623-1655 by Thirumalai Nayakar. Famous for its 14 magnificent gopurams (gateway towers), the tallest of which is 51.9 metres, adorned with over 33,000 colorful sculptures. The 1000-Pillar Hall is another marvel.",
        "lat": 9.9195, "lng": 78.1194, "rating": 4.7,
        "image": "https://images.pexels.com/photos/33116013/pexels-photo-33116013.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_brihadeeswarar",
        "name": "Brihadeeswarar Temple (Big Temple)",
        "city": "Thanjavur", "state": "Tamil Nadu",
        "category": "Temple",
        "description": "The Brihadeeswarar Temple, also known as the Big Temple or Peruvudaiyar Kovil, is a Hindu temple dedicated to Shiva, located in Thanjavur. Built by Emperor Raja Raja Chola I between 1003 and 1010 CE, it is a UNESCO World Heritage Site. The temple's 66-metre tall vimana (temple tower) is one of the tallest in the world, and the massive Nandi (bull) monolith at its entrance weighs about 20 tons. Everything from granite blocks was quarried and transported from over 60 km away.",
        "lat": 10.7828, "lng": 79.1315, "rating": 4.7,
        "image": "https://images.pexels.com/photos/17434765/pexels-photo-17434765.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_jagannath_puri",
        "name": "Jagannath Temple, Puri",
        "city": "Puri", "state": "Odisha",
        "category": "Temple",
        "description": "The Jagannath Temple at Puri is one of the four Char Dham pilgrimage sites and is dedicated to Lord Jagannath (Vishnu). Built in the 12th century by King Anantavarman Chodaganga Deva, its 65-metre high shikhara (spire) dominates Puri's skyline. Famous for the annual Rath Yatra where three massive chariots carry the deities through the streets — the origin of the English word 'juggernaut'. The temple kitchen is the world's largest, feeding up to 100,000 people daily.",
        "lat": 19.8047, "lng": 85.8189, "rating": 4.7,
        "image": "https://images.pexels.com/photos/16637869/pexels-photo-16637869.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_somnath",
        "name": "Somnath Temple",
        "city": "Somnath", "state": "Gujarat",
        "category": "Temple",
        "description": "Somnath Temple is the first among the twelve Jyotirlinga shrines of Shiva. Located on the western coast of Gujarat, it has a legendary history of being destroyed and rebuilt several times — reconstructed most recently in 1951 after India's independence, championed by Sardar Vallabhbhai Patel. Its Chalukya-style architecture features a shikhara rising 155 feet with a 10-ton kalash on top. Situated where the Arabian Sea meets the shore.",
        "lat": 20.8880, "lng": 70.4013, "rating": 4.7,
        "image": "https://images.pexels.com/photos/12980775/pexels-photo-12980775.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_kedarnath",
        "name": "Kedarnath Temple",
        "city": "Kedarnath", "state": "Uttarakhand",
        "category": "Temple",
        "description": "Kedarnath Temple is one of the twelve Jyotirlingas of Shiva and the highest, located at 3,583 metres in the Garhwal Himalayas. Built of interlocking large grey stone slabs, its origins date back over a thousand years, attributed to Adi Shankaracharya. The temple is only accessible between April and November; it remains buried in snow for the rest of the year. It survived the devastating 2013 flash floods due to a large boulder that shielded it.",
        "lat": 30.7345, "lng": 79.0669, "rating": 4.8,
        "image": "https://images.pexels.com/photos/14842809/pexels-photo-14842809.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_badrinath",
        "name": "Badrinath Temple",
        "city": "Badrinath", "state": "Uttarakhand",
        "category": "Temple",
        "description": "Badrinath Temple is a sacred Hindu shrine dedicated to Lord Vishnu, part of the Char Dham pilgrimage in Uttarakhand. Located at 3,133 metres in Badrinath town, between the Nar and Narayan mountain ranges beside the Alaknanda River. The colorful facade (about 15 metres tall) features a small dome painted in gold. The temple is open only from late April to early November each year.",
        "lat": 30.7433, "lng": 79.4938, "rating": 4.7,
        "image": "https://images.pexels.com/photos/18093140/pexels-photo-18093140.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_akshardham_delhi",
        "name": "Swaminarayan Akshardham, Delhi",
        "city": "New Delhi", "state": "Delhi",
        "category": "Temple",
        "description": "Akshardham in Delhi is a Hindu temple and a spiritual-cultural campus, inaugurated in 2005. Certified by Guinness World Records as the world's largest comprehensive Hindu temple. The complex covers 100 acres and features intricately carved pink stone and white marble with over 20,000 idols. Attractions include a musical fountain show, a boat ride through 10,000 years of Indian history, and a stunning central mandir. Note: cameras and phones are not allowed inside.",
        "lat": 28.6127, "lng": 77.2773, "rating": 4.7,
        "image": "https://images.pexels.com/photos/19664458/pexels-photo-19664458.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_lotus_temple",
        "name": "Lotus Temple (Bahá'í House of Worship)",
        "city": "New Delhi", "state": "Delhi",
        "category": "Temple",
        "description": "The Lotus Temple is a Bahá'í House of Worship completed in 1986. Notable for its flower-like shape composed of 27 free-standing marble-clad 'petals' arranged in clusters of three to form nine sides. Winner of numerous architecture awards, it is open to people of all religions to meditate in silence. Surrounded by 9 pools of water and lush gardens on 26 acres.",
        "lat": 28.5535, "lng": 77.2588, "rating": 4.6,
        "image": "https://images.pexels.com/photos/17197070/pexels-photo-17197070.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_siddhivinayak",
        "name": "Siddhivinayak Temple",
        "city": "Mumbai", "state": "Maharashtra",
        "category": "Temple",
        "description": "Siddhivinayak Temple in Prabhadevi, Mumbai, is one of the wealthiest and most famous Hindu temples dedicated to Lord Ganesha. Built in 1801, it houses a black stone idol of Ganesha with the trunk turned to the right — a rare form believed to bring wishes swiftly. The temple's inner sanctum has a wooden shrine with gold-plated door frames. Attracts many Bollywood celebrities and cricketers.",
        "lat": 19.0170, "lng": 72.8300, "rating": 4.6,
        "image": "https://images.pexels.com/photos/17434765/pexels-photo-17434765.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_rameshwaram",
        "name": "Ramanathaswamy Temple, Rameshwaram",
        "city": "Rameshwaram", "state": "Tamil Nadu",
        "category": "Temple",
        "description": "Ramanathaswamy Temple in Rameshwaram is one of the twelve Jyotirlingas of Shiva and one of the four Char Dham pilgrimage sites. Located on Rameshwaram island in the Gulf of Mannar, it has the longest temple corridor in the world (1,220 metres) with over 1,200 elaborately carved pillars. Legend says Lord Rama worshipped Shiva here after defeating Ravana. It has 22 sacred water tanks (theerthams) where pilgrims bathe.",
        "lat": 9.2878, "lng": 79.3172, "rating": 4.7,
        "image": "https://images.pexels.com/photos/12980775/pexels-photo-12980775.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_padmanabhaswamy",
        "name": "Sree Padmanabhaswamy Temple",
        "city": "Thiruvananthapuram", "state": "Kerala",
        "category": "Temple",
        "description": "Sree Padmanabhaswamy Temple in Thiruvananthapuram is a Hindu temple dedicated to Lord Vishnu in a reclining pose. Believed to be one of the richest religious institutions in the world, with treasures worth over $22 billion discovered in its secret vaults in 2011. The temple architecture is a mix of Kerala and Dravidian styles with a 100-foot, seven-storey gopuram. Non-Hindus are not permitted inside; a strict dress code applies.",
        "lat": 8.4826, "lng": 76.9438, "rating": 4.7,
        "image": "https://images.pexels.com/photos/13873620/pexels-photo-13873620.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_iskcon_vrindavan",
        "name": "ISKCON Temple, Vrindavan",
        "city": "Vrindavan", "state": "Uttar Pradesh",
        "category": "Temple",
        "description": "The Sri Krishna Balaram Mandir in Vrindavan is the ISKCON temple established by A.C. Bhaktivedanta Swami Prabhupada in 1975. Located in the birthplace region of Lord Krishna, the temple features exquisite white marble domes, colorful frescoes, and hosts elaborate daily aartis with vibrant kirtans. Home to Prabhupada's samadhi (memorial). A major pilgrimage site for Krishna devotees worldwide.",
        "lat": 27.5675, "lng": 77.6535, "rating": 4.7,
        "image": "https://images.pexels.com/photos/13873620/pexels-photo-13873620.jpeg?auto=compress&cs=tinysrgb&w=940"
    },

    # ========== HILL STATIONS ==========
    {
        "id": "india_shimla",
        "name": "Shimla",
        "city": "Shimla", "state": "Himachal Pradesh",
        "category": "Hill Station",
        "description": "Shimla, the capital of Himachal Pradesh, was the summer capital of British India. Situated at 2,276 metres in the Himalayan foothills, it retains a distinct colonial flavor with Tudor and neo-Gothic buildings. Highlights include The Mall Road (pedestrian shopping avenue), The Ridge, Christ Church (second-oldest church in North India), and the Kalka-Shimla toy train (UNESCO World Heritage). Popular for its pine forests, snow in winter, and cool summers.",
        "lat": 31.1048, "lng": 77.1734, "rating": 4.4,
        "image": "https://images.pexels.com/photos/32945826/pexels-photo-32945826.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_manali",
        "name": "Manali",
        "city": "Manali", "state": "Himachal Pradesh",
        "category": "Hill Station",
        "description": "Manali is a high-altitude resort town in Himachal Pradesh in the Beas River valley at 2,050 metres. A popular gateway for skiing at Solang Valley, trekking to the Parvati Valley, and adventures at Rohtang Pass. Historic Hadimba Temple (built in 1553) sits in a cedar forest. Old Manali retains cafés with a hippie vibe. Base for treks to Lahaul-Spiti and Leh via the Manali-Leh highway.",
        "lat": 32.2432, "lng": 77.1892, "rating": 4.5,
        "image": "https://images.pexels.com/photos/32945826/pexels-photo-32945826.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_dharamshala",
        "name": "Dharamshala & McLeod Ganj",
        "city": "Dharamshala", "state": "Himachal Pradesh",
        "category": "Hill Station",
        "description": "Dharamshala is a city in the Kangra valley of Himachal Pradesh, and home to the Dalai Lama since 1959. Upper Dharamshala (McLeod Ganj) is the seat of the Tibetan government-in-exile and features Tibetan Buddhist culture, monasteries, and prayer flags. Nearby attractions include the Tsuglagkhang Complex, Bhagsu Waterfall, Triund trek, and the ICC-standard cricket stadium — the highest in the world at 1,457 metres.",
        "lat": 32.2190, "lng": 76.3234, "rating": 4.5,
        "image": "https://images.pexels.com/photos/32945826/pexels-photo-32945826.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_darjeeling",
        "name": "Darjeeling",
        "city": "Darjeeling", "state": "West Bengal",
        "category": "Hill Station",
        "description": "Darjeeling is a town in the Lesser Himalayas at 2,045 metres, world-famous for its tea industry and the Darjeeling Himalayan Railway — a UNESCO World Heritage Site. Views of Kanchenjunga (world's third-highest peak) from Tiger Hill at sunrise are iconic. Highlights include the Padmaja Naidu Himalayan Zoological Park, Happy Valley Tea Estate, Peace Pagoda, and the Batasia Loop. Known for the aromatic Darjeeling tea and Tibetan Buddhist culture.",
        "lat": 27.0410, "lng": 88.2663, "rating": 4.5,
        "image": "https://images.pexels.com/photos/32945826/pexels-photo-32945826.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_gangtok",
        "name": "Gangtok",
        "city": "Gangtok", "state": "Sikkim",
        "category": "Hill Station",
        "description": "Gangtok, the capital of Sikkim, is a picturesque hill town at 1,650 metres with stunning views of Mount Kanchenjunga. Known for its clean streets, Buddhist monasteries (Rumtek, Enchey, Do Drul Chorten), and the Nathula Pass on the Indo-China border. MG Marg (pedestrian-only main street) is filled with shops and cafes. Base for visiting Tsomgo Lake and Baba Mandir. Famous for its cable car with panoramic views.",
        "lat": 27.3389, "lng": 88.6065, "rating": 4.6,
        "image": "https://images.pexels.com/photos/32945826/pexels-photo-32945826.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_ooty",
        "name": "Ooty (Ootacamund)",
        "city": "Ooty", "state": "Tamil Nadu",
        "category": "Hill Station",
        "description": "Ooty, or Ootacamund, is a resort town in the Nilgiri Hills of Tamil Nadu at 2,240 metres, once the summer headquarters of the Madras Presidency. Famous for its Nilgiri Mountain Railway (UNESCO Heritage), Botanical Gardens (established 1848), Ooty Lake, and rolling tea plantations. Rose Garden hosts India's largest collection of roses. Best visited April to June and September to November. Known as the 'Queen of Hill Stations'.",
        "lat": 11.4102, "lng": 76.6950, "rating": 4.4,
        "image": "https://images.pexels.com/photos/32945826/pexels-photo-32945826.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_munnar",
        "name": "Munnar",
        "city": "Munnar", "state": "Kerala",
        "category": "Hill Station",
        "description": "Munnar is a hill station in the Western Ghats of Kerala at 1,600 metres, celebrated for its vast tea plantations, rolling hills, and cool climate. Home to the endangered Nilgiri Tahr at Eravikulam National Park. The Neelakurinji flower blooms here once every 12 years (last in 2018) turning the hills purple. Highlights include Tata Tea Museum, Mattupetty Dam, Anamudi (highest peak in South India), and Top Station viewpoint.",
        "lat": 10.0889, "lng": 77.0595, "rating": 4.6,
        "image": "https://images.pexels.com/photos/32945826/pexels-photo-32945826.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_kodaikanal",
        "name": "Kodaikanal",
        "city": "Kodaikanal", "state": "Tamil Nadu",
        "category": "Hill Station",
        "description": "Kodaikanal is a hill station in the Palani Hills of Tamil Nadu at 2,133 metres, known as the 'Princess of Hill Stations'. The star-shaped Kodaikanal Lake at its heart is popular for boating and cycling. Coaker's Walk (a 1 km pedestrian path) offers panoramic valley views. Other attractions include Bryant Park, Pillar Rocks, Silver Cascade Falls, and the Kurinji Andavar Temple. Great for honeymooners and nature lovers.",
        "lat": 10.2381, "lng": 77.4892, "rating": 4.4,
        "image": "https://images.pexels.com/photos/32945826/pexels-photo-32945826.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_nainital",
        "name": "Nainital",
        "city": "Nainital", "state": "Uttarakhand",
        "category": "Hill Station",
        "description": "Nainital is a Himalayan resort town in Uttarakhand at 2,084 metres, built around the eye-shaped Naini Lake. Known for its 19th-century colonial architecture, cool weather, and boating on the lake. Naina Devi Temple sits on the northern shore. Snow View Point (via cable car) offers stunning Himalayan vistas. The Mall Road is lined with shops, cafes, and hotels. Popular starting point for exploring nearby lakes and hills.",
        "lat": 29.3919, "lng": 79.4542, "rating": 4.4,
        "image": "https://images.pexels.com/photos/32945826/pexels-photo-32945826.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_mussoorie",
        "name": "Mussoorie",
        "city": "Mussoorie", "state": "Uttarakhand",
        "category": "Hill Station",
        "description": "Mussoorie is a hill station in the Garhwal Himalayan foothills of Uttarakhand at 2,005 metres, called the 'Queen of the Hills'. Established as a British hill retreat in the 1820s. Highlights include The Mall (main street), Kempty Falls, Gun Hill (second-highest peak), Lal Tibba viewpoint, and Cloud's End. Just 35 km from state capital Dehradun. Cool summers, snowfall in winter.",
        "lat": 30.4598, "lng": 78.0664, "rating": 4.4,
        "image": "https://images.pexels.com/photos/32945826/pexels-photo-32945826.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_coorg",
        "name": "Coorg (Kodagu)",
        "city": "Madikeri", "state": "Karnataka",
        "category": "Hill Station",
        "description": "Coorg, officially Kodagu, is a hilly district in Karnataka often called the 'Scotland of India'. Known for its lush coffee plantations, misty mountains, spice estates, and the Kodava people's distinct culture. Attractions include Abbey Falls, Raja's Seat viewpoint, Namdroling Monastery (Golden Temple with Tibetan Buddhist statues), Dubare Elephant Camp, and the Talakaveri (source of River Cauvery). Best visited October to March.",
        "lat": 12.4244, "lng": 75.7382, "rating": 4.5,
        "image": "https://images.pexels.com/photos/32945826/pexels-photo-32945826.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_lonavala",
        "name": "Lonavala",
        "city": "Lonavala", "state": "Maharashtra",
        "category": "Hill Station",
        "description": "Lonavala is a hill station in the Western Ghats of Maharashtra at 622 metres, a popular weekend getaway from Mumbai and Pune. Famous for chikki (a jaggery-nut candy), the Karla and Bhaja Caves (ancient Buddhist rock-cut monuments), Bhushi Dam (beautiful during monsoon), Tiger's Leap, and Lohagad Fort. During monsoon, waterfalls and greenery peak.",
        "lat": 18.7546, "lng": 73.4083, "rating": 4.3,
        "image": "https://images.pexels.com/photos/32945826/pexels-photo-32945826.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_mahabaleshwar",
        "name": "Mahabaleshwar",
        "city": "Mahabaleshwar", "state": "Maharashtra",
        "category": "Hill Station",
        "description": "Mahabaleshwar is a hill station in the Western Ghats of Maharashtra at 1,353 metres, famous for its strawberry farms and Mapro strawberries. Highlights include Venna Lake, Arthur's Seat viewpoint (the 'Queen of Mahabaleshwar'), Pratapgad Fort (associated with Shivaji), Elephant's Head Point, and Wilson Point (highest). The source of the Krishna River is here. Popular monsoon and winter destination.",
        "lat": 17.9307, "lng": 73.6477, "rating": 4.4,
        "image": "https://images.pexels.com/photos/32945826/pexels-photo-32945826.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_gulmarg",
        "name": "Gulmarg",
        "city": "Gulmarg", "state": "Jammu and Kashmir",
        "category": "Hill Station",
        "description": "Gulmarg is a town, hill station, and popular skiing destination in the Baramulla district of Jammu and Kashmir at 2,650 metres. Home to the world's second-highest operating cable car (Gulmarg Gondola) which reaches 3,979 metres to Apharwat Peak. World-class powder skiing December to March, meadows of wildflowers May to October, and the highest golf course in the world at 2,650 metres.",
        "lat": 34.0484, "lng": 74.3805, "rating": 4.7,
        "image": "https://images.pexels.com/photos/32945826/pexels-photo-32945826.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_leh_ladakh",
        "name": "Leh, Ladakh",
        "city": "Leh", "state": "Ladakh",
        "category": "Hill Station",
        "description": "Leh is the largest town in the Ladakh region of India at 3,500 metres, a high-altitude cold desert with a distinctly Tibetan Buddhist culture. Visited for its stark mountain landscapes, ancient monasteries (Hemis, Thiksey, Diskit), Pangong Tso lake (Bollywood-famous), Nubra Valley with sand dunes and double-humped camels, and Khardung La — one of the world's highest motorable passes at 5,359 metres. Best visited May to September.",
        "lat": 34.1526, "lng": 77.5771, "rating": 4.8,
        "image": "https://images.pexels.com/photos/32945826/pexels-photo-32945826.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_srinagar",
        "name": "Srinagar",
        "city": "Srinagar", "state": "Jammu and Kashmir",
        "category": "Hill Station",
        "description": "Srinagar is the summer capital of Jammu and Kashmir, famous for its Mughal gardens, houseboats on Dal Lake, and shikara boat rides. The city sits at 1,585 metres in the Kashmir Valley. Highlights include Dal Lake with its floating markets and houseboats, Nishat Bagh and Shalimar Bagh (Mughal gardens), Hazratbal Shrine, Jamia Masjid, and Shankaracharya Temple. Kashmiri handicrafts (pashmina shawls, papier-mâché) are world-renowned.",
        "lat": 34.0837, "lng": 74.7973, "rating": 4.6,
        "image": "https://images.pexels.com/photos/32945826/pexels-photo-32945826.jpeg?auto=compress&cs=tinysrgb&w=940"
    },

    # ========== BEACHES ==========
    {
        "id": "india_goa_beaches",
        "name": "Goa Beaches",
        "city": "Goa", "state": "Goa",
        "category": "Beach",
        "description": "Goa's beaches stretch along 105 km of the Arabian Sea coast, drawing visitors year-round. North Goa features popular buzzing beaches like Baga, Calangute, Anjuna (Wednesday flea market), Vagator, and Morjim (turtle nesting). South Goa is quieter with pristine Palolem, Agonda, and Colva. Portuguese colonial architecture, seafood cuisine, feni (local liquor), beach shacks, and vibrant nightlife define the Goan experience.",
        "lat": 15.2993, "lng": 74.1240, "rating": 4.6,
        "image": "https://images.pexels.com/photos/17434765/pexels-photo-17434765.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_kovalam",
        "name": "Kovalam Beach",
        "city": "Kovalam", "state": "Kerala",
        "category": "Beach",
        "description": "Kovalam is an internationally renowned beach with three adjacent crescent beaches along the Arabian Sea, near Thiruvananthapuram. The famous Lighthouse Beach is anchored by a 35-metre-high red-and-white striped lighthouse. Known for ayurvedic spa resorts, catamaran cruises, and beautiful sunsets. Popular since the 1930s, it became a hippie destination in the 1970s and now offers a mix of luxury and backpacker accommodations.",
        "lat": 8.4004, "lng": 76.9787, "rating": 4.3,
        "image": "https://images.pexels.com/photos/17434765/pexels-photo-17434765.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_varkala",
        "name": "Varkala Beach",
        "city": "Varkala", "state": "Kerala",
        "category": "Beach",
        "description": "Varkala Beach, also called Papanasam Beach, is a unique cliff-top beach in Kerala where 15-metre laterite cliffs drop directly to the Arabian Sea. The famous North Cliff has a paved walkway lined with cafés, yoga retreats, ayurvedic centres, and boutique shops. Papanasam Beach is believed to have holy waters that wash away sins. Popular for yoga retreats, surfing lessons, and paragliding.",
        "lat": 8.7379, "lng": 76.7167, "rating": 4.5,
        "image": "https://images.pexels.com/photos/17434765/pexels-photo-17434765.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_gokarna",
        "name": "Gokarna Beaches",
        "city": "Gokarna", "state": "Karnataka",
        "category": "Beach",
        "description": "Gokarna is a temple town in Karnataka with a chain of pristine beaches — Om Beach (shaped like the sacred Om symbol), Kudle Beach, Half Moon Beach, and Paradise Beach. Less commercialized than Goa, it attracts backpackers seeking a quieter beach experience. Also a Hindu pilgrimage site with the Mahabaleshwar Temple housing the Atmalinga. The trek between beaches offers stunning coastal views.",
        "lat": 14.5479, "lng": 74.3188, "rating": 4.5,
        "image": "https://images.pexels.com/photos/17434765/pexels-photo-17434765.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_marina_beach",
        "name": "Marina Beach",
        "city": "Chennai", "state": "Tamil Nadu",
        "category": "Beach",
        "description": "Marina Beach in Chennai is India's longest natural urban beach, stretching 13 km along the Bay of Bengal. The second-longest beach in the world, its wide sandy shore is dotted with memorials to former Tamil Nadu chief ministers, historic colonial-era statues, and the iconic Chennai Lighthouse. The beach is packed at evenings and weekends with families, street food stalls, and horse rides. Not recommended for swimming due to strong currents.",
        "lat": 13.0500, "lng": 80.2824, "rating": 4.3,
        "image": "https://images.unsplash.com/photo-1769598943111-19be2f234028?crop=entropy&cs=srgb&fm=jpg&w=940"
    },
    {
        "id": "india_radhanagar",
        "name": "Radhanagar Beach, Havelock",
        "city": "Havelock Island", "state": "Andaman and Nicobar Islands",
        "category": "Beach",
        "description": "Radhanagar Beach on Havelock Island (Swaraj Dweep) in the Andamans was voted 'Asia's Best Beach' by Time magazine. Its pristine white sand, turquoise waters, and dense tropical forest backdrop are picture-perfect. Ideal for swimming, snorkelling, and spotting stunning sunsets. Elephant Beach nearby offers scuba diving with vibrant coral reefs. Access is via ferry from Port Blair.",
        "lat": 12.0093, "lng": 92.9788, "rating": 4.7,
        "image": "https://images.pexels.com/photos/17434765/pexels-photo-17434765.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_puri_beach",
        "name": "Puri Beach",
        "city": "Puri", "state": "Odisha",
        "category": "Beach",
        "description": "Puri Beach on the Bay of Bengal coast in Odisha is one of India's most famous pilgrimage-beach combos. The beach adjoins the Jagannath Temple town, drawing millions of pilgrims annually. Known for its golden sands, panoramic sea views, and the traditional sand art of Sudarshan Pattnaik. Popular for beach sightseeing at sunrise and sunset.",
        "lat": 19.8135, "lng": 85.8312, "rating": 4.3,
        "image": "https://images.pexels.com/photos/17434765/pexels-photo-17434765.jpeg?auto=compress&cs=tinysrgb&w=940"
    },

    # ========== NATIONAL PARKS & WILDLIFE ==========
    {
        "id": "india_jim_corbett",
        "name": "Jim Corbett National Park",
        "city": "Ramnagar", "state": "Uttarakhand",
        "category": "National Park",
        "description": "Jim Corbett National Park is India's oldest national park, established in 1936 and named after the famed hunter-turned-conservationist Jim Corbett. Located in the Nainital district of Uttarakhand, it spans 520 sq km of Himalayan foothills and is famous for its Bengal tiger population, elephants, leopards, and over 600 bird species. Divided into five zones: Dhikala, Bijrani, Jhirna, Dhela, and Sitabani. Safari bookings must be made online in advance.",
        "lat": 29.5300, "lng": 78.9469, "rating": 4.5,
        "image": "https://images.pexels.com/photos/33116013/pexels-photo-33116013.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_ranthambore",
        "name": "Ranthambore National Park",
        "city": "Sawai Madhopur", "state": "Rajasthan",
        "category": "National Park",
        "description": "Ranthambore National Park is one of the best places in India to spot Bengal tigers in their natural dry deciduous habitat. Spread over 1,334 sq km in Rajasthan, it centers around the imposing 10th-century Ranthambore Fort (UNESCO World Heritage). Home to over 60 tigers, leopards, sloth bears, and hundreds of birds. Divided into 10 zones with tiger sightings most reliable in zones 1-6. Safari options: Gypsy (6-seater) or Canter (20-seater).",
        "lat": 26.0173, "lng": 76.5026, "rating": 4.6,
        "image": "https://images.pexels.com/photos/33116013/pexels-photo-33116013.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_kaziranga",
        "name": "Kaziranga National Park",
        "city": "Kaziranga", "state": "Assam",
        "category": "National Park",
        "description": "Kaziranga National Park in Assam is a UNESCO World Heritage Site home to two-thirds of the world's population of the one-horned Indian rhinoceros (approximately 2,600 individuals). Spread over 430 sq km on the banks of the Brahmaputra River, it also hosts the highest density of tigers in the world, wild water buffalo, elephants, and swamp deer. Elephant safaris and jeep safaris available. Best visited November to April.",
        "lat": 26.5775, "lng": 93.1710, "rating": 4.7,
        "image": "https://images.pexels.com/photos/33116013/pexels-photo-33116013.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_bandhavgarh",
        "name": "Bandhavgarh National Park",
        "city": "Umaria", "state": "Madhya Pradesh",
        "category": "National Park",
        "description": "Bandhavgarh National Park in Madhya Pradesh has one of the highest densities of Bengal tigers in India — roughly 1 tiger per 4 sq km. Set among Vindhya hills and dominated by the 2,000-year-old Bandhavgarh Fort atop a cliff, the park was once the private hunting reserve of the Maharaja of Rewa. It's where India's famous 'white tiger' was first discovered in 1951.",
        "lat": 23.6952, "lng": 81.0294, "rating": 4.6,
        "image": "https://images.pexels.com/photos/33116013/pexels-photo-33116013.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_periyar",
        "name": "Periyar National Park",
        "city": "Thekkady", "state": "Kerala",
        "category": "National Park",
        "description": "Periyar National Park in Kerala is a protected area centered around the artificial Periyar Lake, offering unique boat safaris to spot wildlife along the shoreline. Spread over 925 sq km of dense tropical forests in the Cardamom Hills, it is home to elephants, sambar deer, wild boars, and the endangered Nilgiri tahr. Also famous for its spice plantations (cardamom, pepper, tea) and its tigers (though harder to spot than in North India).",
        "lat": 9.4622, "lng": 77.2379, "rating": 4.5,
        "image": "https://images.pexels.com/photos/33116013/pexels-photo-33116013.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_gir",
        "name": "Gir National Park",
        "city": "Sasan Gir", "state": "Gujarat",
        "category": "National Park",
        "description": "Gir National Park is the only place in the world outside of Africa where lions roam wild — home to the last Asiatic Lions on Earth. Located in Gujarat's Junagadh district, spread over 1,412 sq km. The population has recovered from just 20 lions in 1913 to over 700 today. Also home to leopards, hyenas, jackals, and over 300 bird species. Jeep safaris run in three zones (Gir Jungle Trail, Sasan Gir, Devalia).",
        "lat": 21.1244, "lng": 70.8262, "rating": 4.5,
        "image": "https://images.pexels.com/photos/33116013/pexels-photo-33116013.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_sundarbans",
        "name": "Sundarbans National Park",
        "city": "Sundarbans", "state": "West Bengal",
        "category": "National Park",
        "description": "Sundarbans is the world's largest contiguous mangrove forest, a UNESCO World Heritage Site spanning the deltaic region of the Ganges, Brahmaputra, and Meghna rivers. Famous for its Royal Bengal Tigers — the only tigers in the world adapted to swim across saline waters. Best explored by boat safari through creeks and rivers. Sightings are rare but the mystical setting is unforgettable. Also home to saltwater crocodiles and Gangetic dolphins.",
        "lat": 21.9497, "lng": 88.9200, "rating": 4.4,
        "image": "https://images.pexels.com/photos/33116013/pexels-photo-33116013.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_kanha",
        "name": "Kanha National Park",
        "city": "Mandla", "state": "Madhya Pradesh",
        "category": "National Park",
        "description": "Kanha National Park in Madhya Pradesh inspired Rudyard Kipling's 'The Jungle Book'. Spanning 940 sq km of sal forests and grasslands, it is home to Bengal tigers, leopards, sloth bears, and the successfully reintroduced Barasingha (swamp deer). Divided into four zones: Kanha, Kisli, Mukki, and Sarahi. Best time to visit October to June (closed during monsoon).",
        "lat": 22.3346, "lng": 80.6117, "rating": 4.5,
        "image": "https://images.pexels.com/photos/33116013/pexels-photo-33116013.jpeg?auto=compress&cs=tinysrgb&w=940"
    },

    # ========== SPIRITUAL/PILGRIMAGE CITIES ==========
    {
        "id": "india_varanasi",
        "name": "Varanasi (Kashi/Banaras)",
        "city": "Varanasi", "state": "Uttar Pradesh",
        "category": "Spiritual City",
        "description": "Varanasi, also known as Kashi or Banaras, is one of the oldest continuously inhabited cities in the world (over 3,000 years). Located on the western bank of the Ganges, it is the holiest of the seven sacred cities in Hinduism. Famous for its 88 ghats where pilgrims perform rituals — the most iconic being Dashashwamedh Ghat (evening Ganga Aarti) and Manikarnika Ghat (a cremation ghat). Sunrise boat rides on the Ganges are unmissable.",
        "lat": 25.3176, "lng": 82.9739, "rating": 4.6,
        "image": "https://images.pexels.com/photos/13873620/pexels-photo-13873620.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_rishikesh",
        "name": "Rishikesh",
        "city": "Rishikesh", "state": "Uttarakhand",
        "category": "Spiritual City",
        "description": "Rishikesh, dubbed 'Yoga Capital of the World', sits at the foothills of the Himalayas on the banks of the Ganges. Made famous internationally when The Beatles visited the Maharishi Mahesh Yogi's ashram in 1968. Attractions include Ram Jhula and Lakshman Jhula suspension bridges, Triveni Ghat (evening aarti), Beatles Ashram (Chaurasi Kutia), and numerous yoga schools. Also India's white-water rafting capital.",
        "lat": 30.0869, "lng": 78.2676, "rating": 4.6,
        "image": "https://images.pexels.com/photos/13873620/pexels-photo-13873620.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_haridwar",
        "name": "Haridwar",
        "city": "Haridwar", "state": "Uttarakhand",
        "category": "Spiritual City",
        "description": "Haridwar is one of the seven holiest places for Hindus, where the sacred Ganges enters the plains from the Himalayas. The name literally means 'Gateway to God'. Har Ki Pauri ghat hosts the world-famous Ganga Aarti every evening. Every 12 years, Haridwar hosts the Kumbh Mela — one of the largest religious gatherings on earth. Also the gateway to Char Dham pilgrimages. Mansa Devi and Chandi Devi temples atop hills reached by cable cars.",
        "lat": 29.9457, "lng": 78.1642, "rating": 4.5,
        "image": "https://images.pexels.com/photos/13873620/pexels-photo-13873620.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_pushkar",
        "name": "Pushkar",
        "city": "Pushkar", "state": "Rajasthan",
        "category": "Spiritual City",
        "description": "Pushkar is a Hindu pilgrimage town in Rajasthan built around Pushkar Lake, a sacred lake with 52 ghats. Home to one of the very few Brahma temples in India (Jagat Pita Shri Brahma Mandir). Famous worldwide for the Pushkar Camel Fair (Kartik Purnima, October-November) — one of the world's largest camel and livestock fairs, drawing tourists globally. The old town has colourful bazaars and rooftop cafes.",
        "lat": 26.4899, "lng": 74.5511, "rating": 4.5,
        "image": "https://images.pexels.com/photos/13873620/pexels-photo-13873620.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_bodh_gaya",
        "name": "Bodh Gaya",
        "city": "Bodh Gaya", "state": "Bihar",
        "category": "Spiritual City",
        "description": "Bodh Gaya is where Prince Siddhartha Gautama attained enlightenment and became the Buddha under the Bodhi tree circa 500 BCE. The Mahabodhi Temple, a UNESCO World Heritage Site, marks the exact spot. A direct descendant of the original Bodhi Tree still stands next to the temple. The town has monasteries built by Buddhist countries from around the world — Thai, Japanese, Bhutanese, and more.",
        "lat": 24.6960, "lng": 84.9911, "rating": 4.7,
        "image": "https://images.pexels.com/photos/18093140/pexels-photo-18093140.jpeg?auto=compress&cs=tinysrgb&w=940"
    },

    # ========== NATURAL WONDERS & LAKES ==========
    {
        "id": "india_dal_lake",
        "name": "Dal Lake",
        "city": "Srinagar", "state": "Jammu and Kashmir",
        "category": "Lake",
        "description": "Dal Lake is the second-largest lake in Jammu and Kashmir, integral to tourism in Srinagar and often called the 'Jewel in the Crown of Kashmir'. Famous for its shikaras (traditional wooden boats), houseboats (a legacy of British-era regulations), and floating vegetable markets. Surrounded by the majestic Zabarwan Mountains. Winter transforms it into a partially frozen wonderland; spring brings blooming lotus flowers.",
        "lat": 34.1204, "lng": 74.8624, "rating": 4.6,
        "image": "https://images.pexels.com/photos/32945826/pexels-photo-32945826.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_lake_pichola",
        "name": "Lake Pichola",
        "city": "Udaipur", "state": "Rajasthan",
        "category": "Lake",
        "description": "Lake Pichola is a large artificial freshwater lake in Udaipur, built in 1362 by Pichhu Banjara. Two islands rise from its waters: Jag Niwas (Lake Palace, now a luxury hotel) and Jag Mandir (a beautifully restored palace open to visitors). The lake is best enjoyed on a shikara-style boat ride at sunset, with the City Palace, Bagore ki Haveli, and Aravalli hills as backdrop.",
        "lat": 24.5760, "lng": 73.6800, "rating": 4.7,
        "image": "https://images.pexels.com/photos/3573385/pexels-photo-3573385.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_pangong",
        "name": "Pangong Tso",
        "city": "Ladakh", "state": "Ladakh",
        "category": "Lake",
        "description": "Pangong Tso is a spectacular endorheic lake in the Himalayas at 4,225 metres, 60% of which lies in China (Tibet). Its saline water changes colours from azure to turquoise to emerald throughout the day. Featured in the Bollywood film '3 Idiots'. Located 160 km from Leh, it requires an Inner Line Permit. Best visited May to September; the lake freezes solid in winter. Home to migratory Brahminy ducks and bar-headed geese.",
        "lat": 33.7570, "lng": 78.6660, "rating": 4.8,
        "image": "https://images.pexels.com/photos/32945826/pexels-photo-32945826.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_alleppey",
        "name": "Alleppey (Alappuzha) Backwaters",
        "city": "Alappuzha", "state": "Kerala",
        "category": "Backwater",
        "description": "Alleppey, called the 'Venice of the East', is famous for its intricate backwaters — a network of interconnected canals, rivers, lakes, and inlets. The best way to experience it is a traditional houseboat (kettuvallam) cruise on Vembanad Lake. The annual Nehru Trophy snake boat race in August draws enormous crowds. Highlights include coconut groves, paddy fields at sea level, Kerala cuisine served fresh on the houseboat.",
        "lat": 9.4981, "lng": 76.3388, "rating": 4.6,
        "image": "https://images.pexels.com/photos/17434765/pexels-photo-17434765.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_jog_falls",
        "name": "Jog Falls",
        "city": "Sagara", "state": "Karnataka",
        "category": "Waterfall",
        "description": "Jog Falls in Karnataka's Sagara taluk is one of the tallest waterfalls in India, where the Sharavathi River drops 253 metres from a single rock face in four segments called Raja, Rani, Roarer, and Rocket. Best experienced during monsoon (July-October) when the falls are in full flow. The neighbouring Linganamakki Dam controls the water release, so viewing might be limited outside monsoon.",
        "lat": 14.2298, "lng": 74.8113, "rating": 4.4,
        "image": "https://images.pexels.com/photos/33116013/pexels-photo-33116013.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_dudhsagar",
        "name": "Dudhsagar Falls",
        "city": "Sanguem", "state": "Goa",
        "category": "Waterfall",
        "description": "Dudhsagar Falls, meaning 'Sea of Milk', is a four-tiered waterfall on the Mandovi River at the Karnataka-Goa border, plunging 310 metres. The best way to reach the base is a jeep safari through Bhagwan Mahavir Wildlife Sanctuary. Alternatively, the Konkan Railway passes over the falls on a scenic bridge. Peak flow during monsoon (June-September), though jeep safari operates November to May.",
        "lat": 15.3144, "lng": 74.3140, "rating": 4.6,
        "image": "https://images.pexels.com/photos/33116013/pexels-photo-33116013.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_rann_of_kutch",
        "name": "Rann of Kutch",
        "city": "Kutch", "state": "Gujarat",
        "category": "Desert",
        "description": "The Rann of Kutch is a vast salt marsh in the Thar Desert, spanning approximately 30,000 sq km — one of the largest salt deserts in the world. The Great Rann shimmers pure white in the moonlight. Best visited during the Rann Utsav (November to February), a cultural festival with tent cities, folk music, dance, and camel rides. Home to the Indian Wild Ass Sanctuary. The 'White Desert' becomes a lake during monsoon.",
        "lat": 23.7337, "lng": 69.8597, "rating": 4.7,
        "image": "https://images.pexels.com/photos/3573387/pexels-photo-3573387.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_valley_of_flowers",
        "name": "Valley of Flowers",
        "city": "Chamoli", "state": "Uttarakhand",
        "category": "National Park",
        "description": "The Valley of Flowers National Park is a UNESCO World Heritage Site in Uttarakhand's Chamoli district, spread over 87.5 sq km at an altitude of 3,352-3,658 metres. Between July and September, the valley bursts with over 500 species of alpine flowers including blue Himalayan poppy, primula, and marsh marigold. Requires a moderate trek from Govindghat via Ghangaria. Home to Asiatic black bears, snow leopards, and blue sheep.",
        "lat": 30.7266, "lng": 79.6042, "rating": 4.7,
        "image": "https://images.pexels.com/photos/32945826/pexels-photo-32945826.jpeg?auto=compress&cs=tinysrgb&w=940"
    },

    # ========== MODERN ATTRACTIONS & ENTERTAINMENT ==========
    {
        "id": "india_statue_of_unity",
        "name": "Statue of Unity",
        "city": "Kevadia", "state": "Gujarat",
        "category": "Monument",
        "description": "The Statue of Unity is the world's tallest statue at 182 metres (597 feet), depicting Indian statesman Sardar Vallabhbhai Patel. Inaugurated on 31 October 2018 at Kevadia, Gujarat, on Sadhu Bet island facing the Narmada Dam. Built at a cost of ₹27 billion, the statue's viewing gallery at 153 metres offers panoramic views of the Sardar Sarovar Dam and surrounding Vindhya and Satpura mountains. Nearby attractions include Valley of Flowers, Jungle Safari, and a laser light show.",
        "lat": 21.8380, "lng": 73.7191, "rating": 4.6,
        "image": "https://images.pexels.com/photos/17197070/pexels-photo-17197070.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_bandra_worli",
        "name": "Bandra-Worli Sea Link",
        "city": "Mumbai", "state": "Maharashtra",
        "category": "Modern Attraction",
        "description": "The Bandra–Worli Sea Link (officially the Rajiv Gandhi Sea Link) is a cable-stayed bridge with pre-stressed concrete-steel viaducts, opened in 2010. It links Bandra in Western Suburbs to Worli in South Mumbai, reducing travel time from 60-90 minutes to just 20 minutes. The 8-lane bridge is 5.6 km long. An iconic symbol of modern Mumbai, best viewed lit up at night from Bandstand or Worli Sea Face.",
        "lat": 19.0284, "lng": 72.8163, "rating": 4.6,
        "image": "https://images.pexels.com/photos/17434765/pexels-photo-17434765.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_ramoji_film_city",
        "name": "Ramoji Film City",
        "city": "Hyderabad", "state": "Telangana",
        "category": "Entertainment",
        "description": "Ramoji Film City is the largest integrated film city in the world, spanning 1,666 acres in Hyderabad. Certified by Guinness World Records, it houses about 50 film sets ranging from ancient temples and gardens to airports and metropolitan streetscapes. Also functions as a theme park with rides, shows, and studio tours. Popular attractions include Bahubali Bhavan (from the movie Bahubali), Movie Magic, and Wild West Stunt Show.",
        "lat": 17.2543, "lng": 78.6812, "rating": 4.5,
        "image": "https://images.pexels.com/photos/19824064/pexels-photo-19824064.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_wonderla_bangalore",
        "name": "Wonderla Bangalore",
        "city": "Bengaluru", "state": "Karnataka",
        "category": "Entertainment",
        "description": "Wonderla is one of India's largest amusement parks, located on Mysore Road, about 28 km from Bengaluru. Spread over 82 acres, it has over 60 rides — a mix of land, water, and high-thrill attractions. Highlights include Recoil (Asia's first reverse-looping roller coaster), Y Scream, Insanity, and a wave pool. Also has a resort for overnight stays. Best visited on weekdays to avoid crowds.",
        "lat": 12.8419, "lng": 77.4321, "rating": 4.5,
        "image": "https://images.pexels.com/photos/19824064/pexels-photo-19824064.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_essel_world",
        "name": "EsselWorld & Water Kingdom",
        "city": "Mumbai", "state": "Maharashtra",
        "category": "Entertainment",
        "description": "EsselWorld is one of India's largest amusement parks, located on Gorai Island near Mumbai. Alongside is Water Kingdom, Asia's largest theme water park (over 26 acres). Combined, they offer over 90 rides. Popular attractions include the Roller Coaster, Zip Zap Zoom, Aqua Dive, and Slam Bam. Access requires a short ferry ride from Gorai jetty. A full-day experience for families.",
        "lat": 19.2280, "lng": 72.7955, "rating": 4.3,
        "image": "https://images.pexels.com/photos/19824064/pexels-photo-19824064.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_phoenix_marketcity_chennai",
        "name": "Phoenix Marketcity, Chennai",
        "city": "Chennai", "state": "Tamil Nadu",
        "category": "Shopping Mall",
        "description": "Phoenix Marketcity is one of Chennai's largest shopping malls, spanning 1.4 million sq ft in Velachery. Features over 300 international and Indian brands, a multiplex (PVR ICON), a large food court, and a family entertainment centre. Anchor stores include Lifestyle, Shoppers Stop, Marks & Spencer, and H&M. Popular for weekend outings with dining, shopping, and cinema all under one roof.",
        "lat": 12.9910, "lng": 80.2185, "rating": 4.5,
        "image": "https://images.pexels.com/photos/17434765/pexels-photo-17434765.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_phoenix_marketcity_mumbai",
        "name": "Phoenix Marketcity, Kurla",
        "city": "Mumbai", "state": "Maharashtra",
        "category": "Shopping Mall",
        "description": "Phoenix Marketcity in Kurla is one of Mumbai's largest shopping malls (2.1 million sq ft), featuring over 600 international brands, a PVR multiplex with IMAX, a large food court, entertainment zones, and event spaces. Anchor stores include Zara, H&M, Marks & Spencer, and Big Bazaar. The mall's architecture is themed around European piazzas.",
        "lat": 19.0871, "lng": 72.8880, "rating": 4.4,
        "image": "https://images.pexels.com/photos/17434765/pexels-photo-17434765.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_dlf_mall_noida",
        "name": "DLF Mall of India",
        "city": "Noida", "state": "Uttar Pradesh",
        "category": "Shopping Mall",
        "description": "DLF Mall of India in Noida is India's largest shopping mall by leasable area (~2 million sq ft, 7 floors). Located in Sector 18, it houses 330+ brands, a Fun Cinemas multiplex, a large food court, and a KidZania entertainment centre for children. Anchor stores include H&M, Zara, Uniqlo, and Foodhall. Themed floors represent different global styles (International, Indian, Family, etc.).",
        "lat": 28.5678, "lng": 77.3235, "rating": 4.5,
        "image": "https://images.pexels.com/photos/17434765/pexels-photo-17434765.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_select_citywalk",
        "name": "Select Citywalk",
        "city": "New Delhi", "state": "Delhi",
        "category": "Shopping Mall",
        "description": "Select Citywalk in Saket, South Delhi, is one of India's most premium shopping malls with 1.3 million sq ft of retail space. Home to over 180 leading brands including luxury names, plus dining, entertainment, and event spaces. Features a PVR Superplex multiplex. The open-air plaza with fountains, seating, and events makes it a favorite hangout for Delhiites.",
        "lat": 28.5286, "lng": 77.2199, "rating": 4.6,
        "image": "https://images.pexels.com/photos/17434765/pexels-photo-17434765.jpeg?auto=compress&cs=tinysrgb&w=940"
    },

    # ========== ADDITIONAL POPULAR PLACES ==========
    {
        "id": "india_mysore_palace",
        "name": "Mysore Palace (Amba Vilas Palace)",
        "city": "Mysuru", "state": "Karnataka",
        "category": "Palace",
        "description": "Mysore Palace, also known as Amba Vilas Palace, is the official residence of the Wadiyar dynasty and the seat of the Kingdom of Mysore. The current palace was built between 1897 and 1912 in Indo-Saracenic style. Every Sunday and public holiday evenings, the palace is illuminated by nearly 100,000 light bulbs. During Dasara (Vijayadashami), the palace is the center of Mysore's grand 10-day festival with processions, cultural programs, and lit-up nights.",
        "lat": 12.3051, "lng": 76.6551, "rating": 4.7,
        "image": "https://images.pexels.com/photos/2413613/pexels-photo-2413613.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_golconda_fort",
        "name": "Golconda Fort",
        "city": "Hyderabad", "state": "Telangana",
        "category": "Fort",
        "description": "Golconda Fort is a fortified citadel and ruined city in the western outskirts of Hyderabad. Built between 1518 and 1687 by the Qutb Shahi kings, it is famous for its acoustic marvel — a clap at the entrance's Grand Portico can be heard at the highest point (Bala Hissar Pavilion) nearly a kilometre away. Its diamond mines produced legendary gems including the Koh-i-Noor and the Hope Diamond. Nightly sound and light show narrates its history.",
        "lat": 17.3833, "lng": 78.4011, "rating": 4.5,
        "image": "https://images.pexels.com/photos/3581926/pexels-photo-3581926.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_fatehpur_sikri",
        "name": "Fatehpur Sikri",
        "city": "Agra", "state": "Uttar Pradesh",
        "category": "Heritage",
        "description": "Fatehpur Sikri is a town near Agra, founded in 1571 by Mughal emperor Akbar as his capital. A UNESCO World Heritage Site, it was abandoned after just 15 years due to water shortages but remains one of the finest examples of Mughal architecture. Highlights include the Buland Darwaza (176-foot high entrance, one of the tallest gateways in the world), Jama Masjid, Tomb of Salim Chishti, and the Diwan-i-Khas with its unique central pillar.",
        "lat": 27.0940, "lng": 77.6600, "rating": 4.5,
        "image": "https://images.pexels.com/photos/12980775/pexels-photo-12980775.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_agra_fort",
        "name": "Agra Fort",
        "city": "Agra", "state": "Uttar Pradesh",
        "category": "Fort",
        "description": "Agra Fort is a historical UNESCO World Heritage Site fort built by Mughal emperor Akbar in 1565, later renovated by Shah Jahan in red sandstone and white marble. About 2.5 km from the Taj Mahal, it served as the main residence of the Mughal emperors until 1638. Shah Jahan was imprisoned here by his son Aurangzeb, spending his last years gazing at the Taj Mahal from a marble balcony. Highlights include Diwan-i-Aam, Musamman Burj, Jehangir's Palace, and Sheesh Mahal.",
        "lat": 27.1795, "lng": 78.0211, "rating": 4.5,
        "image": "https://images.pexels.com/photos/12980775/pexels-photo-12980775.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_elephanta_caves",
        "name": "Elephanta Caves",
        "city": "Mumbai", "state": "Maharashtra",
        "category": "Cave/Heritage",
        "description": "Elephanta Caves on Elephanta Island (Gharapuri) in Mumbai Harbour are a UNESCO World Heritage Site featuring rock-cut cave temples dating from the 5th to 8th centuries CE. Dedicated primarily to Lord Shiva, the highlight is the 20-foot-tall three-headed Trimurti Sadashiva sculpture representing Shiva as Creator, Preserver, and Destroyer. Access is via a scenic 1-hour ferry ride from the Gateway of India.",
        "lat": 18.9633, "lng": 72.9315, "rating": 4.4,
        "image": "https://images.pexels.com/photos/14842809/pexels-photo-14842809.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_lakshadweep",
        "name": "Lakshadweep Islands",
        "city": "Lakshadweep", "state": "Lakshadweep",
        "category": "Beach",
        "description": "Lakshadweep is a group of 36 islands in the Arabian Sea, of which only 10 are inhabited. Known for its pristine coral atolls, turquoise lagoons, and untouched beaches. Only Agatti, Bangaram, Kavaratti, Kadmat, and Minicoy are open to tourists (permits required). Ideal for scuba diving, snorkelling, and kayaking. Home to over 600 marine species and 100+ coral species. Undisturbed by mass tourism, making it a true tropical paradise.",
        "lat": 10.5667, "lng": 72.6417, "rating": 4.7,
        "image": "https://images.pexels.com/photos/17434765/pexels-photo-17434765.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_qutb_shahi_tombs",
        "name": "Qutb Shahi Tombs",
        "city": "Hyderabad", "state": "Telangana",
        "category": "Heritage",
        "description": "The Qutb Shahi Tombs, located about 1 km from Golconda Fort, house the tombs of seven Qutb Shahi sultans who ruled the Golconda Kingdom (1518-1687). The Indo-Islamic style domed structures set in landscaped gardens showcase Persian, Pashtun, and Hindu architectural elements. Recently restored to their former glory. A serene and less crowded alternative to explore Hyderabad's royal past.",
        "lat": 17.3960, "lng": 78.3971, "rating": 4.4,
        "image": "https://images.pexels.com/photos/12980775/pexels-photo-12980775.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_hyderabad_hussain_sagar",
        "name": "Hussain Sagar Lake",
        "city": "Hyderabad", "state": "Telangana",
        "category": "Lake",
        "description": "Hussain Sagar is a heart-shaped artificial lake built by Hazrat Hussain Shah Wali in 1563. It separates the twin cities of Hyderabad and Secunderabad. Central highlight: an 18-metre monolithic granite statue of Gautama Buddha installed on Rock of Gibraltar in the lake's middle — one of the largest monolithic statues in India. The Tank Bund road along the lake features statues of 33 Telugu icons. Popular for evening walks, boating, and hot air balloon rides.",
        "lat": 17.4239, "lng": 78.4738, "rating": 4.3,
        "image": "https://images.pexels.com/photos/17434765/pexels-photo-17434765.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_juhu_beach",
        "name": "Juhu Beach",
        "city": "Mumbai", "state": "Maharashtra",
        "category": "Beach",
        "description": "Juhu Beach is one of Mumbai's most popular beaches along the Arabian Sea, stretching 6 km. Famous for its lively evening scene with street food vendors selling pav bhaji, bhelpuri, pani puri, and vada pav. The beach is also a starlit venue — surrounded by upscale residences of Bollywood celebrities like Amitabh Bachchan. Great for horse rides, camel rides, and monsoon walks (though not for swimming).",
        "lat": 19.0989, "lng": 72.8261, "rating": 4.2,
        "image": "https://images.pexels.com/photos/17434765/pexels-photo-17434765.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_marine_drive",
        "name": "Marine Drive (Queen's Necklace)",
        "city": "Mumbai", "state": "Maharashtra",
        "category": "Landmark",
        "description": "Marine Drive is a 3 km-long C-shaped boulevard along the coast of Mumbai, from Nariman Point to the foot of Malabar Hill. Also known as the 'Queen's Necklace' because at night, its curve of street lights resembles a strung pearl necklace. The waterfront promenade is a Mumbai institution — for morning joggers, evening strollers, and lovers watching the sunset. Chowpatty Beach at its end hosts the famous Ganpati visarjan.",
        "lat": 18.9430, "lng": 72.8238, "rating": 4.6,
        "image": "https://images.pexels.com/photos/17434765/pexels-photo-17434765.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_lalbagh",
        "name": "Lalbagh Botanical Garden",
        "city": "Bengaluru", "state": "Karnataka",
        "category": "Garden",
        "description": "Lalbagh Botanical Garden in Bengaluru is a 240-acre botanical garden with over 1,800 species of tropical, subtropical, and medicinal plants. Commissioned by Hyder Ali in 1760 and finished by his son Tipu Sultan. The centerpiece is the Glass House modeled after London's Crystal Palace, hosting biannual flower shows on Republic Day and Independence Day. Also features an aquarium, lake, and one of the oldest rock formations on Earth (peninsular gneiss, 3,000 million years old).",
        "lat": 12.9507, "lng": 77.5848, "rating": 4.5,
        "image": "https://images.pexels.com/photos/33116013/pexels-photo-33116013.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_cubbon_park",
        "name": "Cubbon Park",
        "city": "Bengaluru", "state": "Karnataka",
        "category": "Garden",
        "description": "Cubbon Park is a landmark 'lung' area of 300 acres in the heart of Bengaluru. Originally created in 1870, it houses over 6,000 plants and trees, statues, and colonial-era buildings including the State Central Library, Vidhana Soudha, and High Court. Popular for morning walks, joggers, and 'Cubbon Park Sundays' when it's closed to vehicles. Home to the annual Bengaluru International Book Festival.",
        "lat": 12.9762, "lng": 77.5929, "rating": 4.6,
        "image": "https://images.pexels.com/photos/33116013/pexels-photo-33116013.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_iskcon_bangalore",
        "name": "ISKCON Temple, Bangalore",
        "city": "Bengaluru", "state": "Karnataka",
        "category": "Temple",
        "description": "The Sri Radha Krishna Chandra Temple by ISKCON in Bengaluru is one of the largest Krishna-Hindu temples in the world. Located on Hare Krishna Hill in Rajajinagar, it combines traditional South Indian temple architecture with modern glass and steel design. Features a 17-metre golden dhwaja-stambha (flagpole), a 3.5-tonne bronze deity of Krishna, and one of India's largest kitchens serving free prasadam.",
        "lat": 13.0100, "lng": 77.5511, "rating": 4.7,
        "image": "https://images.pexels.com/photos/13873620/pexels-photo-13873620.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_vidhana_soudha",
        "name": "Vidhana Soudha",
        "city": "Bengaluru", "state": "Karnataka",
        "category": "Landmark",
        "description": "Vidhana Soudha is the seat of the Karnataka state legislature, a magnificent granite building completed in 1956. Designed in a Neo-Dravidian style with elements of Indo-Saracenic and Dravidian architecture. The building's most iconic feature is a giant inscription over its entrance: 'Government Work is God's Work'. Illuminated on Sundays and public holidays. Best photographed from the Cubbon Park side.",
        "lat": 12.9797, "lng": 77.5912, "rating": 4.6,
        "image": "https://images.pexels.com/photos/17197070/pexels-photo-17197070.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_bangalore_palace",
        "name": "Bangalore Palace",
        "city": "Bengaluru", "state": "Karnataka",
        "category": "Palace",
        "description": "Bangalore Palace is a royal palace built in 1878 inspired by Windsor Castle in England, with Tudor architecture, turrets, fortified towers, and Gothic windows. Owned by the Mysore Royal Family (Wadiyars), it spans 45,000 sq ft with beautifully carved wooden interiors, elegant wood carvings, and Floral motifs paintings. Its extensive grounds host major concerts and events.",
        "lat": 12.9985, "lng": 77.5920, "rating": 4.3,
        "image": "https://images.pexels.com/photos/2413613/pexels-photo-2413613.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_wagah_border",
        "name": "Wagah Border",
        "city": "Amritsar", "state": "Punjab",
        "category": "Landmark",
        "description": "Wagah is a village and border crossing between India and Pakistan, 24 km from Amritsar. Famous worldwide for the daily 'Beating Retreat' ceremony held just before sunset. Soldiers from both countries perform a synchronized, elaborate flag-lowering ritual with dramatic marching and high leg kicks — a mix of aggression and camaraderie that draws thousands of spectators daily. Combine with a visit to the Golden Temple in Amritsar.",
        "lat": 31.6046, "lng": 74.5734, "rating": 4.6,
        "image": "https://images.pexels.com/photos/17197070/pexels-photo-17197070.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_jallianwala_bagh",
        "name": "Jallianwala Bagh",
        "city": "Amritsar", "state": "Punjab",
        "category": "Landmark",
        "description": "Jallianwala Bagh is a historic garden and 'memorial of national importance' in Amritsar, commemorating the massacre of peaceful Indian protestors on 13 April 1919 by British troops under General Dyer. The Martyrs' Well and preserved bullet-marked walls stand as somber reminders. The site includes a flame-shaped memorial and museum documenting the events that shocked the world and galvanized the Indian independence movement.",
        "lat": 31.6202, "lng": 74.8802, "rating": 4.5,
        "image": "https://images.pexels.com/photos/17197070/pexels-photo-17197070.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_khardung_la",
        "name": "Khardung La Pass",
        "city": "Ladakh", "state": "Ladakh",
        "category": "Mountain Pass",
        "description": "Khardung La is a high mountain pass in Ladakh at 5,359 metres (17,582 ft), historically important as gateway to Nubra Valley. Long claimed as the world's highest motorable pass (though newer roads have surpassed it). Located 40 km from Leh, it's a bucket-list destination for road trippers and motorcyclists. Snow can block the pass in winter; best visited May to September. Requires an Inner Line Permit.",
        "lat": 34.2777, "lng": 77.6042, "rating": 4.6,
        "image": "https://images.pexels.com/photos/32945826/pexels-photo-32945826.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_nubra_valley",
        "name": "Nubra Valley",
        "city": "Nubra", "state": "Ladakh",
        "category": "Valley",
        "description": "Nubra Valley in Ladakh sits between the Karakoram and Ladakh mountain ranges, at the confluence of the Shyok and Nubra rivers. Highlights include the sand dunes of Hunder with rare double-humped Bactrian camel rides, the 32-metre statue of Maitreya Buddha at Diskit Monastery (oldest in Nubra Valley), and Turtuk village — a Balti village that became part of India only in 1971.",
        "lat": 34.6829, "lng": 77.5619, "rating": 4.7,
        "image": "https://images.pexels.com/photos/32945826/pexels-photo-32945826.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_spiti_valley",
        "name": "Spiti Valley",
        "city": "Kaza", "state": "Himachal Pradesh",
        "category": "Valley",
        "description": "Spiti Valley is a cold desert mountain valley in Himachal Pradesh, sitting at 3,810-4,270 metres. Called 'Little Tibet' for its stark landscapes and Tibetan Buddhist culture. Highlights include Key Monastery (1,000-year-old, largest in Spiti), Chandratal Lake (Moon Lake, dries up in winter), Kibber (once world's highest village with electricity), Hikkim (highest post office in the world at 4,440 m), and Tabo Monastery. Accessible June to October.",
        "lat": 32.2461, "lng": 78.0349, "rating": 4.8,
        "image": "https://images.pexels.com/photos/32945826/pexels-photo-32945826.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_auroville",
        "name": "Auroville",
        "city": "Auroville", "state": "Tamil Nadu",
        "category": "Community",
        "description": "Auroville is an experimental universal township founded in 1968 by Mirra Alfassa (The Mother), based on the philosophy of Sri Aurobindo. Located near Puducherry, it aims to be a place of peace, human unity, and spiritual research. The Matrimandir — a giant golden metallic sphere at the town centre — is the symbolic soul of the township, housing a meditation chamber with the world's largest optically perfect crystal.",
        "lat": 12.0058, "lng": 79.8100, "rating": 4.5,
        "image": "https://images.pexels.com/photos/17197070/pexels-photo-17197070.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_pondicherry",
        "name": "Pondicherry (Puducherry)",
        "city": "Puducherry", "state": "Puducherry",
        "category": "City",
        "description": "Pondicherry, officially Puducherry, is a Union Territory on India's southeast coast with a distinctive French heritage from over 300 years of French rule until 1954. The 'French Quarter' features mustard-yellow colonial buildings, French street names, quiet cobblestone streets, and Rock Beach. Home to Sri Aurobindo Ashram, French cuisine, Auroville nearby, and a laid-back beach town vibe.",
        "lat": 11.9416, "lng": 79.8083, "rating": 4.6,
        "image": "https://images.pexels.com/photos/17434765/pexels-photo-17434765.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_mahabodhi_temple",
        "name": "Mahabodhi Temple",
        "city": "Bodh Gaya", "state": "Bihar",
        "category": "Temple",
        "description": "The Mahabodhi Temple at Bodh Gaya marks the site where Prince Siddhartha Gautama attained enlightenment and became the Buddha. A UNESCO World Heritage Site, the 50-metre-tall temple in the pyramidal style was originally built by Emperor Ashoka in the 3rd century BCE and reconstructed several times. The sacred Bodhi Tree next to the temple is a direct descendant of the original tree under which the Buddha meditated.",
        "lat": 24.6961, "lng": 84.9911, "rating": 4.7,
        "image": "https://images.pexels.com/photos/18093140/pexels-photo-18093140.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_dilwara",
        "name": "Dilwara Jain Temples",
        "city": "Mount Abu", "state": "Rajasthan",
        "category": "Temple",
        "description": "The Dilwara Temples are a group of five Jain temples in Mount Abu, built between the 11th and 13th centuries CE. Made from white marble, they are famous for their extraordinarily detailed carvings, considered among the finest in India — some historians call them 'the most beautiful Jain temples in the world'. The Vimal Vasahi (dedicated to Rishabhadeva) and Luna Vasahi (to Neminatha) are especially exquisite. Cameras not allowed inside.",
        "lat": 24.6091, "lng": 72.7175, "rating": 4.7,
        "image": "https://images.pexels.com/photos/13873620/pexels-photo-13873620.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_mount_abu",
        "name": "Mount Abu",
        "city": "Mount Abu", "state": "Rajasthan",
        "category": "Hill Station",
        "description": "Mount Abu is Rajasthan's only hill station, in the Aravalli Range at 1,220 metres. Popular escape from Rajasthan's summer heat. Nakki Lake — legend says it was dug by gods with their fingernails — is at the town centre. Sunset Point offers stunning views. Guru Shikhar (1,722 m) is the highest peak in the Aravalli Range. Dilwara Jain Temples nearby are a must-visit. Weather is pleasant year-round.",
        "lat": 24.5926, "lng": 72.7156, "rating": 4.3,
        "image": "https://images.pexels.com/photos/32945826/pexels-photo-32945826.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_ajanta_bhaja",
        "name": "Karla and Bhaja Caves",
        "city": "Lonavala", "state": "Maharashtra",
        "category": "Cave/Heritage",
        "description": "The Karla and Bhaja Caves are ancient Buddhist rock-cut cave complexes near Lonavala, dating from the 2nd century BCE. Karla Cave features one of the largest and best-preserved chaitya (prayer hall) with an intricately carved facade and interior columns. Bhaja Caves comprise 22 rock-cut caves with a stupa and a chaitya. Both are located along ancient trade routes across the Western Ghats.",
        "lat": 18.7834, "lng": 73.4737, "rating": 4.3,
        "image": "https://images.pexels.com/photos/14842809/pexels-photo-14842809.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_shantiniketan",
        "name": "Shantiniketan",
        "city": "Bolpur", "state": "West Bengal",
        "category": "Cultural City",
        "description": "Shantiniketan is a small university town founded by Nobel laureate Rabindranath Tagore, home to Visva-Bharati University (a UNESCO recognized institution). Known for its unique open-air classrooms, sculpture-filled campus, and Tagorean cultural heritage. The Poush Mela (December) and Basanta Utsav (Holi celebration) are famous festivals. Tagore's home (Uttarayan complex) is now a museum. A living tribute to Tagore's vision of education in harmony with nature.",
        "lat": 23.6801, "lng": 87.6839, "rating": 4.5,
        "image": "https://images.pexels.com/photos/17197070/pexels-photo-17197070.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_howrah_bridge",
        "name": "Howrah Bridge (Rabindra Setu)",
        "city": "Kolkata", "state": "West Bengal",
        "category": "Landmark",
        "description": "Howrah Bridge, officially Rabindra Setu, is a cantilever bridge over the Hooghly River commissioned in 1943. One of the busiest bridges in the world, carrying over 100,000 vehicles and 150,000 pedestrians daily. An engineering marvel — its main span of 457 metres was the third-longest of its type when built. Iconic symbol of Kolkata, especially spectacular at night when lit up. The Vidyasagar Setu (a newer cable-stayed bridge) is nearby.",
        "lat": 22.5854, "lng": 88.3468, "rating": 4.6,
        "image": "https://images.pexels.com/photos/11667135/pexels-photo-11667135.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_dakshineswar",
        "name": "Dakshineswar Kali Temple",
        "city": "Kolkata", "state": "West Bengal",
        "category": "Temple",
        "description": "Dakshineswar Kali Temple is a Hindu Navratna temple on the eastern bank of the Hooghly River, north of Kolkata. Built in 1855 by Rani Rashmoni, it's famous as the workplace of the 19th-century saint Ramakrishna Paramahamsa. The main temple, dedicated to Goddess Bhavatarini (an aspect of Kali), is surrounded by 12 smaller shrines dedicated to Shiva. Ramakrishna's living quarters are preserved as they were during his lifetime.",
        "lat": 22.6551, "lng": 88.3579, "rating": 4.7,
        "image": "https://images.pexels.com/photos/13873620/pexels-photo-13873620.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_belur_math",
        "name": "Belur Math",
        "city": "Kolkata", "state": "West Bengal",
        "category": "Temple",
        "description": "Belur Math is the headquarters of the Ramakrishna Math and Mission, founded by Swami Vivekananda in 1899. Located on the west bank of the Hooghly River, 6 km from Dakshineswar. Its main temple's architecture uniquely fuses Hindu, Christian, and Islamic motifs, symbolizing the unity of all religions. The complex houses the sacred remains of Ramakrishna and Vivekananda, a museum, and beautifully manicured grounds.",
        "lat": 22.6320, "lng": 88.3573, "rating": 4.8,
        "image": "https://images.pexels.com/photos/13873620/pexels-photo-13873620.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_iskcon_kolkata",
        "name": "Kalighat Temple",
        "city": "Kolkata", "state": "West Bengal",
        "category": "Temple",
        "description": "Kalighat Kali Temple is one of the 51 Shakti Peethas of Hindu goddess worship, believed to be where the toes of the right foot of Goddess Sati fell. Located in South Kolkata, it's older than the city itself (mentioned in texts from the 15th century). The temple attracts thousands of devotees daily, especially during Kali Puja and Durga Puja. Not to be confused with Dakshineswar (which is younger and larger).",
        "lat": 22.5199, "lng": 88.3421, "rating": 4.5,
        "image": "https://images.pexels.com/photos/13873620/pexels-photo-13873620.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_chennai_kapaleeswarar",
        "name": "Kapaleeswarar Temple",
        "city": "Chennai", "state": "Tamil Nadu",
        "category": "Temple",
        "description": "Kapaleeswarar Temple is a 7th-century Hindu temple dedicated to Lord Shiva in Mylapore, Chennai. Its 37-metre gopuram covered in vibrant sculptures is a landmark. The temple was rebuilt in the 16th century by the Vijayanagara rulers after being destroyed by the Portuguese. The temple tank (Kapaleeswarar Tank) is a large water body used for ritual bathing. Best visited during the 10-day Arupathimoovar festival in March/April.",
        "lat": 13.0339, "lng": 80.2699, "rating": 4.7,
        "image": "https://images.pexels.com/photos/33116013/pexels-photo-33116013.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_fort_st_george",
        "name": "Fort St. George",
        "city": "Chennai", "state": "Tamil Nadu",
        "category": "Fort",
        "description": "Fort St. George in Chennai was the first English fortress in India, founded in 1644. It's the origin story of modern Chennai (formerly Madras). The fort now houses the Tamil Nadu Legislative Assembly and Secretariat. Inside, St. Mary's Church (1678) is the oldest Anglican church east of Suez, where Robert Clive and Elihu Yale (founder of Yale University) were married. The Fort Museum showcases British colonial artifacts.",
        "lat": 13.0794, "lng": 80.2879, "rating": 4.4,
        "image": "https://images.pexels.com/photos/17197070/pexels-photo-17197070.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_juna_mahal",
        "name": "Juna Mahal",
        "city": "Dungarpur", "state": "Rajasthan",
        "category": "Palace",
        "description": "Juna Mahal ('Old Palace') is a seven-storey palace built in the 13th century in Dungarpur, Rajasthan, blending fort and palace architecture. Perched on a rocky hill, it features stunning frescoes, miniature paintings depicting Krishna's life, glass and mirror work, and hidden safes and passages. Less touristy than Rajasthan's famous forts — a hidden gem for architecture buffs. Access requires a guide from the current royal family.",
        "lat": 23.8402, "lng": 73.7139, "rating": 4.5,
        "image": "https://images.pexels.com/photos/3573384/pexels-photo-3573384.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_khajuraho_western_group",
        "name": "Kailasa Temple, Ellora",
        "city": "Aurangabad", "state": "Maharashtra",
        "category": "Temple",
        "description": "Kailasa Temple (Cave 16) at Ellora is the largest single monolithic rock-cut Hindu temple in the world. Carved top-down from a single 200,000-ton rock, it's estimated 400,000 tonnes of stone were excavated. Built in the 8th century CE by Rashtrakuta king Krishna I, it's dedicated to Lord Shiva and modeled after Mount Kailash, his mythological abode. A supreme feat of Indian rock-cut architecture and unmatched engineering.",
        "lat": 20.0264, "lng": 75.1791, "rating": 4.9,
        "image": "https://images.pexels.com/photos/14842809/pexels-photo-14842809.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_athirapally",
        "name": "Athirapally Waterfalls",
        "city": "Thrissur", "state": "Kerala",
        "category": "Waterfall",
        "description": "Athirapally Falls is the largest waterfall in Kerala, often called the 'Niagara of India'. Located on the Chalakudy River in the Western Ghats, the falls cascade 24 metres wide and drop from 25 metres. Featured in Bollywood films like 'Bahubali' and 'Raavan'. Surrounded by the Sholayar rainforests, home to four endangered hornbill species. Best visited June to September for peak flow.",
        "lat": 10.2867, "lng": 76.5697, "rating": 4.6,
        "image": "https://images.pexels.com/photos/33116013/pexels-photo-33116013.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_tso_moriri",
        "name": "Tso Moriri Lake",
        "city": "Ladakh", "state": "Ladakh",
        "category": "Lake",
        "description": "Tso Moriri (Mountain Lake) is a mountain lake in the Changthang region of Ladakh at 4,522 metres. About 240 km southeast of Leh, it's less commercialized than Pangong Tso. A Ramsar wetland of international importance, it's a critical habitat for many rare birds including the Bar-headed Goose and Black-necked Crane. Surrounded by the Rupshu Valley and inhabited by the nomadic Changpa people who herd Pashmina goats.",
        "lat": 32.9004, "lng": 78.3175, "rating": 4.8,
        "image": "https://images.pexels.com/photos/32945826/pexels-photo-32945826.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_chilika_lake",
        "name": "Chilika Lake",
        "city": "Puri", "state": "Odisha",
        "category": "Lake",
        "description": "Chilika Lake is the largest coastal lagoon in India and the second-largest brackish-water lagoon in the world, sprawling over 1,100 sq km. A Ramsar site and haven for migratory birds (over 160 species) — the largest wintering ground for migratory birds on the Indian subcontinent. Home to the endangered Irrawaddy dolphin. Best visited November to February for birding and dolphin spotting.",
        "lat": 19.7167, "lng": 85.3167, "rating": 4.5,
        "image": "https://images.pexels.com/photos/17434765/pexels-photo-17434765.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_iskcon_mayapur",
        "name": "ISKCON Mayapur",
        "city": "Mayapur", "state": "West Bengal",
        "category": "Temple",
        "description": "Mayapur is the world headquarters of the International Society for Krishna Consciousness (ISKCON), the birthplace of Chaitanya Mahaprabhu (a Vaishnava saint). Located 130 km from Kolkata on the banks of the Ganges. The under-construction Temple of the Vedic Planetarium will be one of the largest religious buildings in the world when complete. Attracts millions of pilgrims annually. Beautiful complex with gardens, samadhis, and cultural experiences.",
        "lat": 23.4249, "lng": 88.3910, "rating": 4.7,
        "image": "https://images.pexels.com/photos/13873620/pexels-photo-13873620.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_wayanad",
        "name": "Wayanad",
        "city": "Wayanad", "state": "Kerala",
        "category": "Hill Station",
        "description": "Wayanad is a rural district in Kerala's Western Ghats, known for its pristine forests, spice plantations, waterfalls, and ancient caves. Highlights include the 3,000-year-old Edakkal Caves with prehistoric petroglyphs, Chembra Peak (2,100 m) with a heart-shaped lake, Banasura Sagar (India's largest earthen dam), and Wayanad Wildlife Sanctuary (part of the Nilgiri Biosphere). Ideal for treks, spice tours, and treehouse stays.",
        "lat": 11.6854, "lng": 76.1320, "rating": 4.6,
        "image": "https://images.pexels.com/photos/32945826/pexels-photo-32945826.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_thekkady",
        "name": "Thekkady",
        "city": "Thekkady", "state": "Kerala",
        "category": "Hill Station",
        "description": "Thekkady is a scenic hill town in Kerala's Idukki district, surrounding the Periyar Tiger Reserve. Known for its spice plantations (cardamom, pepper, cloves), tea gardens, and the possibility of spotting wildlife on lake boat cruises through Periyar. Nearby attractions include Kumily town for spice shopping, ethnic Kathakali and Kalaripayattu performances, and elephant rides. Bamboo rafting through the reserve is an unforgettable adventure.",
        "lat": 9.6053, "lng": 77.1607, "rating": 4.5,
        "image": "https://images.pexels.com/photos/32945826/pexels-photo-32945826.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_kanyakumari",
        "name": "Kanyakumari",
        "city": "Kanyakumari", "state": "Tamil Nadu",
        "category": "Landmark",
        "description": "Kanyakumari is the southernmost tip of mainland India, where the Arabian Sea, Bay of Bengal, and Indian Ocean meet. Famous for its unique sunrise and sunset viewing on the same day (during certain months, moonrise and sunset can also be viewed simultaneously). Highlights include the Vivekananda Rock Memorial (a small island reached by ferry, where Swami Vivekananda meditated in 1892), the 133-foot Thiruvalluvar Statue, and Kumari Amman Temple.",
        "lat": 8.0883, "lng": 77.5385, "rating": 4.5,
        "image": "https://images.pexels.com/photos/17434765/pexels-photo-17434765.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_belur_halebidu",
        "name": "Chennakesava Temple, Belur",
        "city": "Belur", "state": "Karnataka",
        "category": "Temple",
        "description": "The Chennakesava Temple in Belur was built in 1117 CE by King Vishnuvardhana of the Hoysala Empire, on the banks of the Yagachi River. Dedicated to Lord Vishnu, its exterior is covered with intricate carvings — dancers, musicians, elephants, mythological scenes, and 42 elegant bracket figures. The temple is a UNESCO World Heritage tentative list site (added to inscription 2023). Often paired with the nearby Hoysaleswara Temple at Halebidu.",
        "lat": 13.1636, "lng": 75.8636, "rating": 4.6,
        "image": "https://images.pexels.com/photos/13873620/pexels-photo-13873620.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_hampi_virupaksha",
        "name": "Virupaksha Temple, Hampi",
        "city": "Hampi", "state": "Karnataka",
        "category": "Temple",
        "description": "Virupaksha Temple is the main center of pilgrimage at Hampi and is functionally intact — it has been continuously in worship since at least the 7th century. Part of the UNESCO Group of Monuments at Hampi. Dedicated to Lord Virupaksha (a form of Shiva), it has an impressive 9-storey main gopuram (50 m) at the entrance. Famous for its inverted shadow of the gopuram cast on a wall inside the temple via a pinhole camera effect.",
        "lat": 15.3350, "lng": 76.4600, "rating": 4.7,
        "image": "https://images.pexels.com/photos/16811060/pexels-photo-16811060.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_srirangam",
        "name": "Sri Ranganathaswamy Temple, Srirangam",
        "city": "Tiruchirappalli", "state": "Tamil Nadu",
        "category": "Temple",
        "description": "Sri Ranganathaswamy Temple at Srirangam is one of the largest functioning Hindu temples in the world, spanning 156 acres with 21 gopurams. Dedicated to Lord Ranganatha (a reclining form of Vishnu), it's the most important of the 108 Divya Desams (Vishnu temples). The Rajagopuram (main tower) at 236 feet is one of the tallest temple towers in Asia. Enclosed by seven concentric walls.",
        "lat": 10.8626, "lng": 78.6893, "rating": 4.8,
        "image": "https://images.pexels.com/photos/33116013/pexels-photo-33116013.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_thousand_pillar_temple",
        "name": "Thousand Pillar Temple",
        "city": "Warangal", "state": "Telangana",
        "category": "Temple",
        "description": "The Thousand Pillar Temple, or Rudreshwara Swamy Temple, in Warangal was built in 1163 CE by Rudra Deva of the Kakatiya dynasty. A star-shaped temple with three shrines dedicated to Shiva, Vishnu, and Surya, sharing a central pillared mandapam. Renowned for the intricate carvings on its pillars — supposedly a thousand of them, though not all remain today. A stunning example of Kakatiya architecture.",
        "lat": 17.9689, "lng": 79.6019, "rating": 4.5,
        "image": "https://images.pexels.com/photos/13873620/pexels-photo-13873620.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_orchha",
        "name": "Orchha",
        "city": "Orchha", "state": "Madhya Pradesh",
        "category": "Heritage",
        "description": "Orchha is a medieval town on the banks of the Betwa River, established in the 16th century by Bundela king Rudra Pratap. Known for its Chaturbhuj Temple, Ram Raja Temple (unique in that Lord Ram is worshipped as a king), Jehangir Mahal, and Chhatris (royal cenotaphs) along the river. Beautifully preserved medieval Indian architecture with fewer crowds than more famous sites.",
        "lat": 25.3529, "lng": 78.6392, "rating": 4.5,
        "image": "https://images.pexels.com/photos/3573384/pexels-photo-3573384.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_shani_shingnapur",
        "name": "Shani Shingnapur",
        "city": "Ahmednagar", "state": "Maharashtra",
        "category": "Temple",
        "description": "Shani Shingnapur is a village in Ahmednagar known for its unique Shani Temple dedicated to Lord Shani (Saturn). What makes the village extraordinary: houses have no doors, believing Shani himself will punish any thieves. Only Saturdays draw huge crowds. The deity is a self-manifested black stone believed to have been discovered by a shepherd 300+ years ago.",
        "lat": 19.7548, "lng": 74.7580, "rating": 4.4,
        "image": "https://images.pexels.com/photos/13873620/pexels-photo-13873620.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_shirdi",
        "name": "Sai Baba Temple, Shirdi",
        "city": "Shirdi", "state": "Maharashtra",
        "category": "Temple",
        "description": "The Shirdi Sai Baba Temple is dedicated to Sai Baba of Shirdi, a beloved 19th-20th century Indian spiritual master revered by both Hindus and Muslims. Located in Shirdi village, Maharashtra. The temple houses Baba's samadhi (mausoleum) and a life-size marble statue. One of the wealthiest temples in India, attracting over 25,000 pilgrims daily and over 100,000 on weekends. Known for the free langar (community kitchen) serving thousands.",
        "lat": 19.7663, "lng": 74.4772, "rating": 4.8,
        "image": "https://images.pexels.com/photos/13873620/pexels-photo-13873620.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_ajmer_dargah",
        "name": "Ajmer Sharif Dargah",
        "city": "Ajmer", "state": "Rajasthan",
        "category": "Shrine",
        "description": "Ajmer Sharif Dargah is a Sufi shrine of the revered saint Moinuddin Chishti (Khwaja Gharib Nawaz), located in Ajmer. A sacred site venerated by Muslims and Hindus alike, drawing pilgrims from across the world. The Urs festival, marking the saint's death anniversary, sees over 400,000 devotees. Historical patrons include Mughal emperors Akbar and Shah Jahan. Located in the heart of Ajmer with narrow lanes leading to the beautiful marble-white shrine.",
        "lat": 26.4557, "lng": 74.6284, "rating": 4.7,
        "image": "https://images.pexels.com/photos/13873620/pexels-photo-13873620.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_haji_ali",
        "name": "Haji Ali Dargah",
        "city": "Mumbai", "state": "Maharashtra",
        "category": "Shrine",
        "description": "Haji Ali Dargah is a mosque and tomb located on an islet off the coast of Worli in Mumbai. Built in 1431 in memory of a wealthy Muslim merchant Sayyed Peer Haji Ali Shah Bukhari, who gave up his worldly possessions before making a pilgrimage to Mecca. The white Indo-Islamic structure is only accessible via a 500-metre causeway during low tide, giving it the appearance of floating on the Arabian Sea.",
        "lat": 18.9827, "lng": 72.8087, "rating": 4.5,
        "image": "https://images.pexels.com/photos/17434765/pexels-photo-17434765.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_char_dham_dwarka",
        "name": "Dwarkadhish Temple, Dwarka",
        "city": "Dwarka", "state": "Gujarat",
        "category": "Temple",
        "description": "The Dwarkadhish Temple, also called Jagat Mandir, is dedicated to Lord Krishna as 'King of Dwarka'. One of the Char Dham (four sacred pilgrimage sites) as designated by Adi Shankaracharya. The current 5-storey temple dates from the 16th century but the site's origins are attributed to Krishna's great-grandson Vajranabha over 2,500 years ago. Its 78-metre-tall Shikhara flies a giant flag changed five times daily.",
        "lat": 22.2394, "lng": 68.9678, "rating": 4.7,
        "image": "https://images.pexels.com/photos/13873620/pexels-photo-13873620.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_gwalior_fort",
        "name": "Gwalior Fort",
        "city": "Gwalior", "state": "Madhya Pradesh",
        "category": "Fort",
        "description": "Gwalior Fort is a hill fort near Gwalior described by Mughal emperor Babur as 'the pearl in the necklace of the forts of Hind'. Standing 100 metres above the surrounding plain, its ochre-red sandstone walls run 3 km. Notable structures include the Man Singh Palace with intricate tile work, Teli ka Mandir (highest structure), Gwalior State Museum, and rock-cut Jain sculptures. Best visited with the evening sound & light show.",
        "lat": 26.2296, "lng": 78.1683, "rating": 4.5,
        "image": "https://images.pexels.com/photos/3581926/pexels-photo-3581926.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_bhimbetka",
        "name": "Bhimbetka Rock Shelters",
        "city": "Raisen", "state": "Madhya Pradesh",
        "category": "Heritage",
        "description": "Bhimbetka Rock Shelters is a UNESCO World Heritage Site featuring some of the earliest traces of human life in India — cave paintings dating back at least 30,000 years (Mesolithic Period). Located 45 km from Bhopal in the Vindhya Range. Over 750 rock shelters, 500+ with paintings, depict scenes of daily life, hunting, dancing, warfare, and animals — providing invaluable insights into prehistoric human civilization.",
        "lat": 22.9382, "lng": 77.6060, "rating": 4.5,
        "image": "https://images.pexels.com/photos/14842809/pexels-photo-14842809.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_gateway_of_india_museum",
        "name": "Chhatrapati Shivaji Maharaj Vastu Sangrahalaya",
        "city": "Mumbai", "state": "Maharashtra",
        "category": "Museum",
        "description": "The Chhatrapati Shivaji Maharaj Vastu Sangrahalaya (formerly Prince of Wales Museum) is Mumbai's premier museum, established in 1922. The Indo-Saracenic building houses over 50,000 artifacts including ancient Indus Valley civilization pieces, Mughal miniature paintings, Chinese and Japanese porcelain, and natural history collections. A Grade I Heritage Building of Mumbai.",
        "lat": 18.9269, "lng": 72.8324, "rating": 4.6,
        "image": "https://images.pexels.com/photos/17434765/pexels-photo-17434765.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
    {
        "id": "india_national_museum",
        "name": "National Museum, New Delhi",
        "city": "New Delhi", "state": "Delhi",
        "category": "Museum",
        "description": "The National Museum in New Delhi is India's largest museum, established in 1949. Its collection of over 200,000 artifacts spans 5,000 years of Indian history, including the Harappan Civilization gallery, Buddhist relics, Mughal miniature paintings, and jewellery from various dynasties. Highlights include a 4,000-year-old Dancing Girl from Mohenjo-daro and the Chola-era bronze Nataraja.",
        "lat": 28.6120, "lng": 77.2197, "rating": 4.5,
        "image": "https://images.pexels.com/photos/17197070/pexels-photo-17197070.jpeg?auto=compress&cs=tinysrgb&w=940"
    },
]
