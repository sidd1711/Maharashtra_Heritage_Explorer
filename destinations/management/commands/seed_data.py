from django.contrib.auth.models import User
from django.core.management.base import BaseCommand
from destinations.models import (
    Destination,
    DestinationCategory,
    District,
    Region,
)
from heritage.models import HeritageArticle
from resources.models import VisitorResource
from reviews.models import DestinationReview


class Command(BaseCommand):
    help = 'Populate authentic Maharashtra heritage destinations, categories, regions, articles, and resources.'

    def handle(self, *args, **options):
        self.stdout.write('Seeding Maharashtra Heritage Explorer data...')

        # 1. Regions
        regions_data = [
            ('Western Maharashtra', 'Home to the Sahyadri ranges, historic Maratha forts, Pune, and Kolhapur.'),
            ('Konkan', 'Maharashtra\'s scenic Arabian Sea coastline, sea forts, and coastal temples.'),
            ('Marathwada', 'Region of UNESCO World Heritage rock-cut caves, Daulatabad, and Deccan history.'),
            ('Vidarbha', 'Eastern Maharashtra, famed for wildlife sanctuaries, forests, and ancient temples.'),
            ('Khandesh', 'Northern Maharashtra, known for Satpura ranges, forts, and cultural heritage.'),
        ]
        regions = {}
        for name, desc in regions_data:
            reg, _ = Region.objects.get_or_create(name=name, defaults={'description': desc})
            regions[name] = reg

        # 2. Districts
        districts_data = [
            ('Raigad', 'Konkan'),
            ('Mumbai', 'Konkan'),
            ('Sindhudurg', 'Konkan'),
            ('Thane', 'Konkan'),
            ('Pune', 'Western Maharashtra'),
            ('Satara', 'Western Maharashtra'),
            ('Kolhapur', 'Western Maharashtra'),
            ('Ahmednagar', 'Western Maharashtra'),
            ('Chhatrapati Sambhajinagar', 'Marathwada'),
            ('Chandrapur', 'Vidarbha'),
            ('Buldhana', 'Vidarbha'),
            ('Nashik', 'Khandesh'),
            ('Jalgaon', 'Khandesh'),
        ]
        districts = {}
        for d_name, r_name in districts_data:
            dist, _ = District.objects.get_or_create(
                name=d_name, defaults={'region': regions[r_name]}
            )
            districts[d_name] = dist

        # 3. Categories
        categories_data = [
            ('Historical Forts', 'fa-solid fa-chess-rook', 'Hill forts and sea forts of the Sahyadris and Konkan coast.'),
            ('Ancient Caves', 'fa-solid fa-mountain-sun', 'UNESCO World Heritage rock-cut Buddhist, Hindu, and Jain caves.'),
            ('Temples and Religious Sites', 'fa-solid fa-gopuram', 'Historic temples and sacred pilgrimage heritage.'),
            ('Museums and Monuments', 'fa-solid fa-landmark', 'Palaces, wadas, and historical monuments.'),
            ('Beaches and Coastal Attractions', 'fa-solid fa-water', 'Konkan beaches, coastal forts, and marine heritage.'),
            ('Nature and Wildlife', 'fa-solid fa-tree', 'National parks, biodiversity hotspots, and Western Ghats reserves.'),
            ('Cultural Heritage', 'fa-solid fa-masks-theater', 'Living traditions, folk arts, and heritage precincts.'),
            ('Hill Stations and Scenic Plateaus', 'fa-solid fa-mountain', 'Western Ghats hill stations, valleys, and UNESCO floral plateaus.'),
            ('Waterfalls and Lakes', 'fa-solid fa-droplet', 'Natural crater lakes, monsoon cascades, and scenic reservoirs.'),
        ]
        categories = {}
        for c_name, icon, desc in categories_data:
            cat, _ = DestinationCategory.objects.get_or_create(
                name=c_name, defaults={'icon_class': icon, 'description': desc}
            )
            categories[c_name] = cat

        # 4. Authentic Maharashtra Destinations
        destinations_data = [
            {
                'name': 'Raigad Fort',
                'category': 'Historical Forts',
                'district': 'Raigad',
                'short_description': 'The historic mountain capital of the Maratha Empire where Chhatrapati Shivaji Maharaj was crowned in 1674.',
                'historical_background': (
                    'Originally known as Rairi, the hill fort was captured and extensively rebuilt by Chhatrapati Shivaji Maharaj '
                    'in the 17th century under the architectural supervision of Hiroji Indulkar. On June 6, 1674, Raigad served as the '
                    'venue for Chhatrapati Shivaji Maharaj\'s coronation as Chhatrapati of the Maratha Empire.'
                ),
                'cultural_importance': (
                    'Raigad Fort stands as a premier symbol of Maratha sovereignty, administrative planning, and hill-fort engineering. '
                    'Key structures include the Rajbhavan, Takmak Tok, Hirakani Buruj, Jagadishwar Temple, and the Samadhi of Chhatrapati Shivaji Maharaj.'
                ),
                'latitude': 18.234700,
                'longitude': 73.446400,
                'visiting_hours': '8:00 AM to 6:00 PM (Ropeway timings subject to weather)',
                'entry_fee': 'Information not available (Ropeway tickets charged separately)',
                'estimated_cost_inr': None,
                'accessibility_info': 'Accessible via a ~1,737-step stone trek from Pachad base or via the Raigad Ropeway.',
                'best_season': 'October to March',
                'travel_tips': 'Carry sufficient drinking water and wear sturdy footwear. Start early morning to avoid afternoon heat.',
                'nearby_attractions': 'Pachad (Jijamata Samadhi), Mahad, Pratapgad Fort',
                'source_reference': 'Archaeological Survey of India (ASI) & Maharashtra Tourism Development Corporation (MTDC)',
                'is_featured': True,
                'is_popular': True,
            },
            {
                'name': 'Shivneri Fort',
                'category': 'Historical Forts',
                'district': 'Pune',
                'short_description': 'The 17th-century hill fort near Junnar revered as the birthplace of Chhatrapati Shivaji Maharaj.',
                'historical_background': (
                    'Strategically located near Junnar along ancient trade routes to the Konkan coast, Shivneri Fort has roots '
                    'dating back to the Satavahana and Yadav periods. Chhatrapati Shivaji Maharaj was born here on February 19, 1630.'
                ),
                'cultural_importance': (
                    'Known for its seven defensive gates, rock-cut water cisterns (Ganga-Jamuna), Shivai Devi Temple, and the '
                    'memorial marking the birthplace of Chhatrapati Shivaji Maharaj.'
                ),
                'latitude': 19.199700,
                'longitude': 73.858600,
                'visiting_hours': 'Sunrise to Sunset',
                'entry_fee': 'Information not available',
                'estimated_cost_inr': None,
                'accessibility_info': 'Well-laid stone steps through seven gates from the base near Junnar.',
                'best_season': 'July to February',
                'travel_tips': 'Combine with nearby Lenyadri and Ozar Ashtavinayak temples.',
                'nearby_attractions': 'Lenyadri Caves, Ozar Ganpati Temple, Junnar',
                'source_reference': 'Archaeological Survey of India (ASI)',
                'is_featured': True,
                'is_popular': True,
            },
            {
                'name': 'Sinhagad Fort',
                'category': 'Historical Forts',
                'district': 'Pune',
                'short_description': 'Iconic Sahyadri hill fortress south-west of Pune, famed for the 1670 Battle of Sinhagad led by Tanaji Malusare.',
                'historical_background': (
                    'Historically called Kondhana, the fort witnessed numerous sieges and became legendary during the 1670 nocturnal '
                    'assault led by Subhedar Tanaji Malusare, who recaptured it for the Maratha Empire.'
                ),
                'cultural_importance': (
                    'Features the Tanaji Malusare memorial, Rajaram Maharaj Samadhi, Pune Darwaza, Kalyan Darwaza, and Devtake water tank.'
                ),
                'latitude': 18.366300,
                'longitude': 73.755900,
                'visiting_hours': '6:00 AM to 6:00 PM',
                'entry_fee': 'Information not available',
                'estimated_cost_inr': None,
                'accessibility_info': 'Motorable road up to the upper plateau parking; also popular for trekking from Atkarwadi.',
                'best_season': 'June to February',
                'travel_tips': 'Monsoon fog can reduce visibility; exercise caution near cliff edges.',
                'nearby_attractions': 'Khadakwasla Dam, Panshet, Pune City',
                'source_reference': 'Maharashtra Gazetteer & Pune District Tourism',
                'is_featured': False,
                'is_popular': True,
            },
            {
                'name': 'Shaniwar Wada',
                'category': 'Museums and Monuments',
                'district': 'Pune',
                'short_description': 'Historic 18th-century fortified palace in Pune that served as the seat of the Peshwas of the Maratha Empire.',
                'historical_background': (
                    'Constructed in 1732 by Peshwa Bajirao I, Shaniwar Wada was the political center of Maratha administration until 1818. '
                    'A major fire in 1828 destroyed much of the wooden superstructure, leaving the massive stone ramparts, gateways, and foundations.'
                ),
                'cultural_importance': (
                    'Famous for its imposing Dilli Darwaza with iron spikes, Hazari Karanje (lotus fountain), and Maratha-era urban architecture.'
                ),
                'latitude': 18.519600,
                'longitude': 73.855300,
                'visiting_hours': '9:30 AM to 5:30 PM',
                'entry_fee': 'Information not available',
                'estimated_cost_inr': None,
                'accessibility_info': 'Located in central Pune with level garden pathways on the ground level.',
                'best_season': 'October to March',
                'travel_tips': 'Visit in the late afternoon to explore the illuminated ramparts and nearby heritage streets.',
                'nearby_attractions': 'Lal Mahal, Dagdusheth Halwai Ganpati, Raja Dinkar Kelkar Museum',
                'source_reference': 'Archaeological Survey of India (ASI)',
                'is_featured': True,
                'is_popular': False,
            },
            {
                'name': 'Ajanta Caves',
                'category': 'Ancient Caves',
                'district': 'Chhatrapati Sambhajinagar',
                'short_description': 'UNESCO World Heritage site featuring 30 rock-cut Buddhist cave monuments famous for ancient murals and sculptures.',
                'historical_background': (
                    'Carved into a horseshoe-shaped basalt cliff along the Waghora River between the 2nd century BCE and 6th century CE '
                    'under Satavahana and Vakataka patronage, the caves served as monasteries (viharas) and prayer halls (chaityas).'
                ),
                'cultural_importance': (
                    'Renowned worldwide for extraordinarily preserved fresco paintings depicting the Jataka tales and Buddhist iconography.'
                ),
                'latitude': 20.551900,
                'longitude': 75.703300,
                'visiting_hours': '9:00 AM to 5:00 PM (Closed Mondays)',
                'entry_fee': 'Information not available',
                'estimated_cost_inr': None,
                'accessibility_info': 'Shuttle buses operate from the visitor center to the cave base; steps lead to cave entrances.',
                'best_season': 'October to March',
                'travel_tips': 'Flash photography is strictly prohibited inside painted caves to protect pigments.',
                'nearby_attractions': 'Ellora Caves, Daulatabad Fort, Bibi Ka Maqbara',
                'source_reference': 'UNESCO World Heritage Centre & ASI',
                'is_featured': True,
                'is_popular': True,
            },
            {
                'name': 'Ellora Caves',
                'category': 'Ancient Caves',
                'district': 'Chhatrapati Sambhajinagar',
                'short_description': 'UNESCO World Heritage complex of 34 rock-cut Buddhist, Hindu, and Jain caves, home to the monolithic Kailasa Temple.',
                'historical_background': (
                    'Excavated between the 6th and 10th centuries CE, Ellora showcases remarkable religious harmony with 12 Buddhist, '
                    '17 Hindu, and 5 Jain caves carved out of the Charanandri hills.'
                ),
                'cultural_importance': (
                    'Cave 16 (Kailasa Temple), commissioned by Rashtrakuta ruler Krishna I, is the largest single monolithic rock excavation in the world.'
                ),
                'latitude': 20.026800,
                'longitude': 75.177100,
                'visiting_hours': '6:00 AM to 6:00 PM (Closed Tuesdays)',
                'entry_fee': 'Information not available',
                'estimated_cost_inr': None,
                'accessibility_info': 'Kailasa Temple courtyard is relatively level; upper galleries involve stone steps.',
                'best_season': 'October to March',
                'travel_tips': 'Allocate at least half a day to explore Caves 10, 16, and the Jain group (Caves 30–34).',
                'nearby_attractions': 'Grishneshwar Jyotirlinga Temple, Daulatabad Fort, Khuldabad',
                'source_reference': 'UNESCO World Heritage Centre & ASI',
                'is_featured': True,
                'is_popular': True,
            },
            {
                'name': 'Elephanta Caves',
                'category': 'Ancient Caves',
                'district': 'Mumbai',
                'short_description': 'UNESCO World Heritage rock-cut Shaivite caves on Gharapuri Island in Mumbai Harbour.',
                'historical_background': (
                    'Dating primarily to the 5th–6th centuries CE, the island was originally called Gharapuri before Portuguese explorers '
                    'named it Elephanta after a stone elephant sculpture.'
                ),
                'cultural_importance': (
                    'Cave 1 houses the monumental 20-foot Trimurti (Sadashiva) sculpture, representing a masterpiece of classical Indian rock-cut art.'
                ),
                'latitude': 18.963300,
                'longitude': 72.931500,
                'visiting_hours': '9:00 AM to 5:30 PM (Closed Mondays)',
                'entry_fee': 'Information not available',
                'estimated_cost_inr': None,
                'accessibility_info': 'Reached via ferry from Gateway of India (~1 hour), followed by ~120 steps up the hill.',
                'best_season': 'November to March',
                'travel_tips': 'Ferry services may be suspended during heavy monsoon swells.',
                'nearby_attractions': 'Gateway of India, Chhatrapati Shivaji Maharaj Vastu Sangrahalaya',
                'source_reference': 'UNESCO World Heritage Centre & ASI',
                'is_featured': False,
                'is_popular': True,
            },
            {
                'name': 'Pratapgad Fort',
                'category': 'Historical Forts',
                'district': 'Satara',
                'short_description': 'Mountain fortress near Mahabaleshwar, site of the historic 1659 Battle of Pratapgad.',
                'historical_background': (
                    'Commissioned by Chhatrapati Shivaji Maharaj and completed in 1656 under Moropant Trimbak Pingle, Pratapgad '
                    'guarded the Par Pass connecting the Deccan plateau to Konkan.'
                ),
                'cultural_importance': (
                    'Houses the Bhavani Mata Temple, Afzal Khan\'s tomb at the foothills, and a prominent bronze equestrian statue of Chhatrapati Shivaji Maharaj.'
                ),
                'latitude': 17.937300,
                'longitude': 73.578400,
                'visiting_hours': '6:00 AM to 6:00 PM',
                'entry_fee': 'Information not available',
                'estimated_cost_inr': None,
                'accessibility_info': 'Road access up to the lower approach followed by stone steps to the upper balekilla.',
                'best_season': 'October to May',
                'travel_tips': 'Often combined with a visit to Mahabaleshwar and Panchgani.',
                'nearby_attractions': 'Mahabaleshwar, Arthur\'s Seat, Venna Lake',
                'source_reference': 'Satara District Gazetteer',
                'is_featured': False,
                'is_popular': False,
            },
            {
                'name': 'Daulatabad Fort',
                'category': 'Historical Forts',
                'district': 'Chhatrapati Sambhajinagar',
                'short_description': 'Formidable 12th-century conical hill fortress (Devagiri) renowned for its concentric defenses and Chand Minar.',
                'historical_background': (
                    'Founded as Devagiri by the Yadava dynasty in the late 12th century, it later served as a major Deccan stronghold '
                    'and briefly the capital under Muhammad bin Tughluq in the 14th century.'
                ),
                'cultural_importance': (
                    'Features ingenious medieval military architecture including the Andheri (dark passage), moats, false gates, and the 64-meter Chand Minar.'
                ),
                'latitude': 19.942800,
                'longitude': 75.213100,
                'visiting_hours': '8:00 AM to 6:00 PM',
                'entry_fee': 'Information not available',
                'estimated_cost_inr': None,
                'accessibility_info': 'Steep climb (~750 steps) with narrow dark rock-cut passages; torch recommended.',
                'best_season': 'October to March',
                'travel_tips': 'Carry a flashlight for the Andheri passage and avoid midday sun.',
                'nearby_attractions': 'Ellora Caves, Khuldabad, Bibi Ka Maqbara',
                'source_reference': 'Archaeological Survey of India (ASI)',
                'is_featured': False,
                'is_popular': False,
            },
            {
                'name': 'Kolhapur Mahalaxmi Temple',
                'category': 'Temples and Religious Sites',
                'district': 'Kolhapur',
                'short_description': 'Ancient Chalukya-era temple dedicated to Goddess Ambabai (Mahalaxmi), one of the revered Shakti Peethas.',
                'historical_background': (
                    'Originally constructed around the 7th century CE under the Chalukya dynasty and expanded by the Shilahara and Yadava rulers, '
                    'the temple showcases intricate Hemadpanthi-style black stone carvings.'
                ),
                'cultural_importance': (
                    'Celebrated for the Kirnotsav festival when the setting sun\'s rays illuminate the sanctum idol directly.'
                ),
                'latitude': 16.694800,
                'longitude': 74.222900,
                'visiting_hours': '4:30 AM to 10:30 PM (subject to temple rituals)',
                'entry_fee': 'Free general entry',
                'estimated_cost_inr': 0,
                'accessibility_info': 'Located in central Kolhapur with accessible courtyard pathways.',
                'best_season': 'October to March',
                'travel_tips': 'Observe modest dress code and footwear deposit counters outside the complex.',
                'nearby_attractions': 'New Palace Museum, Rankala Lake, Panhala Fort',
                'source_reference': 'Maharashtra Gazetteer & Paschim Maharashtra Devasthan Samiti',
                'is_featured': True,
                'is_popular': True,
            },
            {
                'name': 'Sindhudurg Fort',
                'category': 'Beaches and Coastal Attractions',
                'district': 'Sindhudurg',
                'short_description': '17th-century sea fort built on Kurte Island off Malvan coast by Chhatrapati Shivaji Maharaj.',
                'historical_background': (
                    'Constructed between 1664 and 1667 under the supervision of Hiroji Indulkar, Sindhudurg Fort anchored the Maratha naval defense.'
                ),
                'cultural_importance': (
                    'Known for its zigzagging ramparts, hidden entrance, freshwater wells on a saltwater island, and the Shri Shivrajeshwar Temple.'
                ),
                'latitude': 16.040500,
                'longitude': 73.459600,
                'visiting_hours': '8:00 AM to 6:00 PM',
                'entry_fee': 'Information not available (Boat ferry charged at Malvan jetty)',
                'estimated_cost_inr': None,
                'accessibility_info': 'Reached via short boat ride from Malvan jetty (weather permitting).',
                'best_season': 'November to March',
                'travel_tips': 'Boat operations close during the monsoon season (June–September).',
                'nearby_attractions': 'Tarkarli Beach, Rock Garden Malvan, Vijaydurg Fort',
                'source_reference': 'Archaeological Survey of India (ASI) & MTDC',
                'is_featured': False,
                'is_popular': False,
            },
            {
                'name': 'Tadoba-Andhari Tiger Reserve',
                'category': 'Nature and Wildlife',
                'district': 'Chandrapur',
                'short_description': 'Maharashtra\'s oldest and largest national park, preserving dry deciduous forests and rich wildlife in Vidarbha.',
                'historical_background': (
                    'Named after the local deity Taru (Tadoba) and the Andhari River, Tadoba National Park was established in 1955 '
                    'and merged with Andhari Wildlife Sanctuary in 1995.'
                ),
                'cultural_importance': (
                    'A vital conservation landscape supporting Bengal tigers, leopards, sloth bears, gaurs, and diverse avifauna.'
                ),
                'latitude': 20.228600,
                'longitude': 79.354700,
                'visiting_hours': 'Morning and Afternoon Safari Slots (Closed Tuesdays in core zones)',
                'entry_fee': 'Information not available (Online safari permits required via Maharashtra Forest Dept.)',
                'estimated_cost_inr': None,
                'accessibility_info': 'Accessible via Chandrapur railway station (~45 km) or Nagpur airport (~140 km).',
                'best_season': 'November to May',
                'travel_tips': 'Book official safari permits well in advance through the Maharashtra Forest Department portal.',
                'nearby_attractions': 'Moharli Gate, Kolara Gate, Chandrapur Fort',
                'source_reference': 'Maharashtra Forest Department',
                'is_featured': False,
                'is_popular': False,
            },
            {
                'name': 'Bibi Ka Maqbara',
                'category': 'Museums and Monuments',
                'district': 'Chhatrapati Sambhajinagar',
                'short_description': '17th-century Mughal mausoleum commissioned by Prince Azam Shah in memory of his mother Dilras Banu Begum.',
                'historical_background': (
                    'Built in 1660 CE under the Mughal Empire, Bibi Ka Maqbara was designed by architect Ata-ullah (son of Ustad Ahmad Lahori, '
                    'principal designer of the Taj Mahal). Its striking resemblance to the Taj Mahal earned it the epithet "Taj of the Deccan".'
                ),
                'cultural_importance': (
                    'Surrounded by a formal Charbagh garden with axial water channels, fountains, and four corner minarets, it is one of '
                    'the finest examples of Mughal architecture in the Deccan.'
                ),
                'latitude': 19.901500,
                'longitude': 75.320300,
                'visiting_hours': '8:00 AM to 8:00 PM',
                'entry_fee': 'Information not available',
                'estimated_cost_inr': None,
                'accessibility_info': 'Located within Chhatrapati Sambhajinagar city limits with paved garden walkways.',
                'best_season': 'October to March',
                'travel_tips': 'Visit near sunset when the marble dome and facade are illuminated.',
                'nearby_attractions': 'Panchakki, Daulatabad Fort, Ellora Caves',
                'source_reference': 'Wikipedia & Archaeological Survey of India (ASI)',
                'is_featured': True,
                'is_popular': True,
            },
            {
                'name': 'Lonar Crater Lake',
                'category': 'Waterfalls and Lakes',
                'district': 'Buldhana',
                'short_description': 'A notified National Geo-heritage Monument formed by a hypervelocity meteorite impact in Deccan basalt.',
                'historical_background': (
                    'Estimated to have formed during the Pleistocene epoch (approx. 35,000–50,000 years ago), Lonar Lake has a mean diameter '
                    'of about 1.2 km and is one of the very few known hypervelocity impact craters in basaltic rock on Earth.'
                ),
                'cultural_importance': (
                    'The lake is both saline and alkaline, supporting unique microbial ecosystems, while its rim houses ancient medieval temples '
                    'including Daitya Sudan Temple and Gomukh Temple.'
                ),
                'latitude': 19.976000,
                'longitude': 76.508300,
                'visiting_hours': '6:00 AM to 6:00 PM',
                'entry_fee': 'Information not available',
                'estimated_cost_inr': None,
                'accessibility_info': 'Viewing points on the crater rim are road-accessible; descending to the lake shore involves a steep forest trail.',
                'best_season': 'October to February',
                'travel_tips': 'Hire an authorized local geo-guide to understand the impact geology and rim temples.',
                'nearby_attractions': 'Daitya Sudan Temple, Gomukh Temple, Kamalaja Devi Temple',
                'source_reference': 'Wikipedia & Geological Survey of India (GSI)',
                'is_featured': False,
                'is_popular': True,
            },
            {
                'name': 'Kaas Plateau',
                'category': 'Hill Stations and Scenic Plateaus',
                'district': 'Satara',
                'short_description': 'UNESCO World Natural Heritage basaltic plateau famed for its seasonal carpet of over 850 species of wildflowers.',
                'historical_background': (
                    'Part of the Western Ghats UNESCO World Natural Heritage Site (inscribed 2012), the Kaas Plateau (Kaas Pathar) sits at an '
                    'elevation of roughly 1,200 meters and transforms into a vibrant floral meadow every post-monsoon.'
                ),
                'cultural_importance': (
                    'Home to numerous endemic and threatened plant species, including carnivorous Drosera, wild orchids, and Balsam varieties.'
                ),
                'latitude': 17.720000,
                'longitude': 73.822800,
                'visiting_hours': '7:00 AM to 6:00 PM (Regulated slots during peak bloom)',
                'entry_fee': 'Information not available (Online slot booking required during bloom season)',
                'estimated_cost_inr': None,
                'accessibility_info': 'Paved road from Satara (~25 km); designated walking paths protect fragile flora.',
                'best_season': 'Late August to October',
                'travel_tips': 'Stay strictly on marked trails and avoid plucking any wildflowers.',
                'nearby_attractions': 'Kaas Lake, Thoseghar Waterfalls, Sajjangad Fort',
                'source_reference': 'Wikipedia & UNESCO Western Ghats',
                'is_featured': True,
                'is_popular': True,
            },
            {
                'name': 'Trimbakeshwar Shiva Temple',
                'category': 'Temples and Religious Sites',
                'district': 'Nashik',
                'short_description': 'Ancient Hindu temple at the foot of Brahmagiri hills, revered as one of the twelve sacred Jyotirlingas.',
                'historical_background': (
                    'The present black-stone temple was reconstructed in the 18th century by Peshwa Balaji Bajirao (Nanasaheb) at the site '
                    'of an earlier shrine near the origin of the Godavari River.'
                ),
                'cultural_importance': (
                    'Houses a unique three-faced Jyotirlinga symbolizing Brahma, Vishnu, and Shiva, alongside the sacred Kushavarta Tirtha tank.'
                ),
                'latitude': 19.932200,
                'longitude': 73.530700,
                'visiting_hours': '5:30 AM to 9:00 PM',
                'entry_fee': 'Free general darshan (Special darshan queues separate)',
                'estimated_cost_inr': 0,
                'accessibility_info': 'Located in Trimbak town (~28 km from Nashik city) with paved approach roads.',
                'best_season': 'October to March',
                'travel_tips': 'Early morning visits offer shorter darshan queues and views of Brahmagiri mist.',
                'nearby_attractions': 'Brahmagiri Hill, Anjaneri Fort, Sula Vineyards, Nashik',
                'source_reference': 'Wikipedia & Shri Trimbakeshwar Sansthan',
                'is_featured': False,
                'is_popular': True,
            },
            {
                'name': 'Tarkarli Beach',
                'category': 'Beaches and Coastal Attractions',
                'district': 'Sindhudurg',
                'short_description': 'Pristine Konkan coastline known for clear turquoise waters, coral reefs, and the Karli river estuary.',
                'historical_background': (
                    'Situated near Malvan along the Konkan coast, Tarkarli sits close to historic Maratha naval strongholds including '
                    'Sindhudurg Fort and Padmagad Fort.'
                ),
                'cultural_importance': (
                    'Celebrated for Malvani coastal cuisine, traditional fishing communities, and marine biodiversity along the Sindhudurg coast.'
                ),
                'latitude': 16.013600,
                'longitude': 73.489200,
                'visiting_hours': 'Open 24 hours (Water activities subject to weather)',
                'entry_fee': 'Free beach access',
                'estimated_cost_inr': 0,
                'accessibility_info': 'Accessible by road from Kudal railway station (~33 km) and Malvan town (~6 km).',
                'best_season': 'November to March',
                'travel_tips': 'Combine a morning boat trip to Sindhudurg Fort with a sunset walk along Tarkarli.',
                'nearby_attractions': 'Sindhudurg Fort, Devbagh Sangam, Tsunami Island',
                'source_reference': 'Wikipedia & Maharashtra Tourism (MTDC)',
                'is_featured': False,
                'is_popular': True,
            },
            {
                'name': 'Mahabaleshwar',
                'category': 'Hill Stations and Scenic Plateaus',
                'district': 'Satara',
                'short_description': 'Premier Sahyadri hill station perched at 1,353 meters, famous for panoramic viewpoints, Krishna origin, and strawberries.',
                'historical_background': (
                    'Known historically for the ancient Mahabaleshwar Temple (Panchganga Mandir) and later developed as the summer capital '
                    'of the Bombay Presidency in the 19th century.'
                ),
                'cultural_importance': (
                    'Source of five sacred rivers at Panchganga Temple and India\'s primary hub for strawberry cultivation and Sahyadri viewpoints.'
                ),
                'latitude': 17.923700,
                'longitude': 73.658600,
                'visiting_hours': 'Open year-round',
                'entry_fee': 'Free town access',
                'estimated_cost_inr': 0,
                'accessibility_info': 'Well-connected by road from Pune (~120 km) and Satara (~55 km).',
                'best_season': 'October to June',
                'travel_tips': 'Visit Arthur\'s Seat, Elephant\'s Head Point, and Lingmala Waterfall for classic valley vistas.',
                'nearby_attractions': 'Pratapgad Fort, Panchgani, Venna Lake, Lingmala Waterfall',
                'source_reference': 'Wikipedia & Satara District Gazetteer',
                'is_featured': False,
                'is_popular': True,
            },
            {
                'name': 'Aga Khan Palace',
                'category': 'Museums and Monuments',
                'district': 'Pune',
                'short_description': '1892 Italianate palace in Pune deeply linked to India\'s freedom movement and Mahatma Gandhi.',
                'historical_background': (
                    'Built by Sultan Muhammed Shah Aga Khan III in 1892 to provide famine employment, the palace served as the internment '
                    'site for Mahatma Gandhi, Kasturba Gandhi, and Mahadev Desai during the 1942 Quit India Movement.'
                ),
                'cultural_importance': (
                    'Today houses a museum preserving personal artifacts, photographs, and the samadhis of Kasturba Gandhi and Mahadev Desai.'
                ),
                'latitude': 18.552500,
                'longitude': 73.901500,
                'visiting_hours': '9:00 AM to 5:30 PM',
                'entry_fee': 'Information not available',
                'estimated_cost_inr': None,
                'accessibility_info': 'Located in Yerwada, Pune with flat lawn pathways and ground-floor museum galleries.',
                'best_season': 'October to March',
                'travel_tips': 'Allow 1–2 hours to explore the Gandhi Memorial archive and surrounding gardens.',
                'nearby_attractions': 'Shaniwar Wada, Pataleshwar Cave Temple, Osho Teerth Park',
                'source_reference': 'Wikipedia & Gandhi National Memorial Society',
                'is_featured': False,
                'is_popular': False,
            },
            {
                'name': 'Panhala Fort',
                'category': 'Historical Forts',
                'district': 'Kolhapur',
                'short_description': 'Largest hill fort in the Kolhapur region, associated with Chhatrapati Shivaji Maharaj and Baji Prabhu Deshpande.',
                'historical_background': (
                    'Originally built by the Shilahara dynasty in the 12th century and fortified under the Adil Shahi and Maratha rulers, '
                    'Panhala was the site of Chhatrapati Shivaji Maharaj\'s historic 1660 escape to Vishalgad via Pawankhind.'
                ),
                'cultural_importance': (
                    'Features Sajja Kothi, Teen Darwaza, Ambarkhana granaries, and Someshwar Temple.'
                ),
                'latitude': 16.811400,
                'longitude': 74.107800,
                'visiting_hours': '6:00 AM to 6:00 PM',
                'entry_fee': 'Information not available',
                'estimated_cost_inr': None,
                'accessibility_info': 'Motorable road leads directly onto the fort plateau from Kolhapur (~20 km).',
                'best_season': 'July to February',
                'travel_tips': 'Explore Teen Darwaza and Sajja Kothi early morning for clear valley views.',
                'nearby_attractions': 'Kolhapur Mahalaxmi Temple, Jyotiba Temple, Pawankhind',
                'source_reference': 'Wikipedia & Kolhapur District Gazetteer',
                'is_featured': False,
                'is_popular': False,
            },
            {
                'name': 'Matheran',
                'category': 'Hill Stations and Scenic Plateaus',
                'district': 'Raigad',
                'short_description': 'Asia\'s only automobile-free eco-sensitive hill station, famous for its heritage narrow-gauge toy train and red laterite trails.',
                'historical_background': (
                    'Discovered in 1850 by Hugh Poyntz Malet, Collector of Thane, and connected in 1907 by the Neral–Matheran Light Railway '
                    'engineered by Abdul Hussain Adamjee Peerbhoy.'
                ),
                'cultural_importance': (
                    'Preserves colonial-era heritage bungalows, dense Western Ghats forest cover, and 38 scenic viewpoints including Panorama Point.'
                ),
                'latitude': 18.988600,
                'longitude': 73.271200,
                'visiting_hours': 'Open year-round',
                'entry_fee': 'Information not available (Municipal eco-entry fee at Dasturi Naka)',
                'estimated_cost_inr': None,
                'accessibility_info': 'No motor vehicles allowed beyond Dasturi Naka; explore on foot, horseback, or hand-pulled rickshaw.',
                'best_season': 'October to May',
                'travel_tips': 'Wear comfortable walking shoes for the red laterite trails.',
                'nearby_attractions': 'Charlotte Lake, Echo Point, Panorama Point, Prabalgad Fort',
                'source_reference': 'Wikipedia & Central Railway Heritage',
                'is_featured': False,
                'is_popular': True,
            },
            {
                'name': 'Bhimashankar Wildlife Sanctuary',
                'category': 'Nature and Wildlife',
                'district': 'Pune',
                'short_description': 'Protected Western Ghats rainforest around the sacred Bhimashankar Jyotirlinga, habitat of the Indian Giant Squirrel (Shekru).',
                'historical_background': (
                    'Declared a wildlife sanctuary in 1985 to protect the sacred groves (Devrais) and evergreen forests around the '
                    'source of the Bhima River.'
                ),
                'cultural_importance': (
                    'Home to Maharashtra\'s state animal, the Malabar/Indian Giant Squirrel (Shekru), alongside the ancient Hemadpanthi Bhimashankar Temple.'
                ),
                'latitude': 19.072100,
                'longitude': 73.535700,
                'visiting_hours': '6:00 AM to 6:00 PM',
                'entry_fee': 'Information not available',
                'estimated_cost_inr': None,
                'accessibility_info': 'Road-accessible from Pune (~110 km) and Karjat.',
                'best_season': 'October to February',
                'travel_tips': 'Maintain silence in forest trails near Gupt Bhimashankar to spot Shekru in the canopy.',
                'nearby_attractions': 'Bhimashankar Temple, Hanuman Lake, Nagphani Point',
                'source_reference': 'Wikipedia & Maharashtra Forest Department',
                'is_featured': False,
                'is_popular': False,
            },
            {
                'name': 'Kala Ghoda Art Precinct',
                'category': 'Cultural Heritage',
                'district': 'Mumbai',
                'short_description': 'South Mumbai\'s crescent-shaped cultural district renowned for Victorian Gothic heritage buildings, museums, and the annual Arts Festival.',
                'historical_background': (
                    'Named after a black stone equestrian statue of King Edward VII that once stood in the square, the precinct evolved '
                    'in the 19th and 20th centuries into Mumbai\'s premier hub of art galleries, libraries, and heritage architecture.'
                ),
                'cultural_importance': (
                    'Anchors the Chhatrapati Shivaji Maharaj Vastu Sangrahalaya, Jehangir Art Gallery, David Sassoon Library, and the Kala Ghoda Arts Festival.'
                ),
                'latitude': 18.927700,
                'longitude': 72.832300,
                'visiting_hours': 'Precinct open 24 hours (Galleries typically 11:00 AM to 7:00 PM)',
                'entry_fee': 'Free precinct walk (Individual museum fees vary)',
                'estimated_cost_inr': 0,
                'accessibility_info': 'Pedestrian-friendly streets in Fort, South Mumbai, near Churchgate and CSMT stations.',
                'best_season': 'November to February',
                'travel_tips': 'Visit in February if you wish to experience the annual nine-day Kala Ghoda Arts Festival.',
                'nearby_attractions': 'Gateway of India, Marine Drive, Chhatrapati Shivaji Maharaj Terminus',
                'source_reference': 'Wikipedia & Kala Ghoda Association',
                'is_featured': False,
                'is_popular': True,
            },
            {
                'name': 'Kalu Waterfall',
                'category': 'Waterfalls and Lakes',
                'district': 'Thane',
                'short_description': 'Spectacular multi-tiered monsoon cascade near Malshej Ghat and Harishchandragad, fed by the Kalu River.',
                'historical_background': (
                    'Located in the rugged Sahyadri escarpment near Khireshwar and Malshej Ghat, the Kalu Waterfall plunges in dramatic '
                    'multi-stage drops from the Harishchandragad plateau into the Konkan valley below.'
                ),
                'cultural_importance': (
                    'A celebrated monsoon trekking landmark in the Malshej–Harishchandragad eco-region, bordered by dense Western Ghats forest '
                    'and historic mountain passes.'
                ),
                'latitude': 19.349000,
                'longitude': 73.776000,
                'visiting_hours': '6:00 AM to 5:30 PM (Best during daylight hours)',
                'entry_fee': 'Free trail access (Local village eco-parking / guide charges optional)',
                'estimated_cost_inr': 0,
                'accessibility_info': 'Accessible via a scenic monsoon trek from Khireshwar village near Malshej Ghat.',
                'best_season': 'July to October (Monsoon & Post-Monsoon)',
                'travel_tips': 'Avoid stepping close to wet cliff edges; strong winds can reverse the waterfall spray upward.',
                'nearby_attractions': 'Malshej Ghat, Harishchandragad Fort, Pimpalgaon Joga Dam',
                'source_reference': 'Maharashtra Tourism & Sahyadri Trekking Records',
                'is_featured': True,
                'is_popular': True,
            },
            {
                'name': 'Thoseghar Waterfalls',
                'category': 'Waterfalls and Lakes',
                'district': 'Satara',
                'short_description': 'Series of cascading waterfalls plunging up to 200 meters in a lush Sahyadri gorge near Satara.',
                'historical_background': (
                    'Situated on the edge of the Konkan escarpment near the Chalkewadi plateau (~20 km from Satara), Thoseghar features '
                    'both smaller stepped falls and a dramatic ~200-meter single plunge into a forested valley.'
                ),
                'cultural_importance': (
                    'One of Maharashtra\'s most prominent monsoon eco-tourism destinations, managed with safe viewing platforms and eco-trails.'
                ),
                'latitude': 17.596400,
                'longitude': 73.845300,
                'visiting_hours': '8:00 AM to 5:30 PM (Daily)',
                'entry_fee': '₹20–₹50 nominal eco-development entry fee',
                'estimated_cost_inr': 30,
                'accessibility_info': 'Road-accessible from Satara with paved walkways leading to fenced viewing decks.',
                'best_season': 'July to November',
                'travel_tips': 'Combine Thoseghar with Chalkewadi Windmill Plateau and Sajjangad Fort on the same day.',
                'nearby_attractions': 'Chalkewadi Windmill Plateau, Kaas Plateau, Sajjangad Fort',
                'source_reference': 'Wikipedia & Satara District Tourism',
                'is_featured': True,
                'is_popular': True,
            },
            {
                'name': 'Randha Falls',
                'category': 'Waterfalls and Lakes',
                'district': 'Ahmednagar',
                'short_description': 'Thundering 45-meter waterfall on the Pravara River set inside a dramatic rocky gorge at Bhandardara.',
                'historical_background': (
                    'Formed where the Pravara River plunges 170 feet (45 meters) into a deep basalt gorge near Wilson Dam, Randha Falls '
                    'is the third-largest waterfall in the Bhandardara region and also powers a nearby hydroelectric station.'
                ),
                'cultural_importance': (
                    'A centerpiece of the Bhandardara eco-tourism belt alongside Arthur Lake and the ancient Amruteshwar Temple at Ratanwadi.'
                ),
                'latitude': 19.538700,
                'longitude': 73.760600,
                'visiting_hours': '7:00 AM to 6:00 PM (Daily)',
                'entry_fee': 'Free viewpoint access',
                'estimated_cost_inr': 0,
                'accessibility_info': 'Easily reachable by road from Bhandardara (~10 km) and Igatpuri.',
                'best_season': 'July to December',
                'travel_tips': 'Visit the Ghorpada Devi Temple perched right on the cliff overlooking the falls.',
                'nearby_attractions': 'Wilson Dam, Arthur Lake, Umbrella Falls, Kalsubai Peak',
                'source_reference': 'Wikipedia & Ahmednagar District Gazetteer',
                'is_featured': False,
                'is_popular': True,
            },
            {
                'name': 'Lingmala Waterfall',
                'category': 'Waterfalls and Lakes',
                'district': 'Satara',
                'short_description': 'Scenic 600-foot cascade surrounded by dense evergreen forests along the Mahabaleshwar–Panchgani road.',
                'historical_background': (
                    'Fed by the Venna River, Lingmala Waterfall drops in two distinct stages—a gentle upper cascade popular with families '
                    'and a soaring 600-foot main plunge visible from the forest viewpoint.'
                ),
                'cultural_importance': (
                    'A hallmark natural attraction of the Mahabaleshwar plateau within the Western Ghats biodiversity corridor.'
                ),
                'latitude': 17.921800,
                'longitude': 73.686500,
                'visiting_hours': '8:00 AM to 5:30 PM (Daily)',
                'entry_fee': '₹20 nominal forest check-post entry fee',
                'estimated_cost_inr': 20,
                'accessibility_info': 'Located ~6 km from Mahabaleshwar; ~1.5 km paved forest walk from the gate.',
                'best_season': 'July to December',
                'travel_tips': 'Wear non-slip footwear during monsoon showers along the stone forest steps.',
                'nearby_attractions': 'Mahabaleshwar, Venna Lake, Mapro Garden, Panchgani',
                'source_reference': 'Wikipedia & Maharashtra Forest Department',
                'is_featured': False,
                'is_popular': True,
            },
            {
                'name': 'Amboli Waterfall',
                'category': 'Waterfalls and Lakes',
                'district': 'Sindhudurg',
                'short_description': 'Popular roadside cascade in the mist-laden Amboli Ghat hill station, one of India\'s wettest biodiversity hotspots.',
                'historical_background': (
                    'Nestled in the southern Sahyadris along the Savantwadi–Belgaum ghat road, Amboli receives some of Maharashtra\'s '
                    'heaviest monsoon rainfall, feeding numerous seasonal waterfalls including the famous main Amboli Waterfall.'
                ),
                'cultural_importance': (
                    'Recognized globally by ecologists for endemic amphibians and flora of the Western Ghats.'
                ),
                'latitude': 15.964700,
                'longitude': 73.997800,
                'visiting_hours': '6:00 AM to 6:00 PM (Daily)',
                'entry_fee': 'Free access',
                'estimated_cost_inr': 0,
                'accessibility_info': 'Directly accessible along the Amboli Ghat state highway with stepped viewpoints.',
                'best_season': 'June to October',
                'travel_tips': 'Visit early morning on weekdays during monsoon to avoid weekend ghat traffic.',
                'nearby_attractions': 'Hiranyakeshi Temple, Kavlesad Point, Nangartaas Waterfall',
                'source_reference': 'Wikipedia & Sindhudurg District Tourism',
                'is_featured': False,
                'is_popular': True,
            },
            {
                'name': 'Vajrai Waterfall',
                'category': 'Waterfalls and Lakes',
                'district': 'Satara',
                'short_description': 'One of India\'s tallest three-tiered waterfalls (~260 meters) plunging down a sheer cliff near Bhambavli and Kaas.',
                'historical_background': (
                    'Originating from the Urmodi River near Bhambavli village in Satara district, Vajrai (Bhambavli Vajrai) drops across '
                    'three dramatic tiers totaling roughly 260 meters (853 feet).'
                ),
                'cultural_importance': (
                    'Maintains water flow well beyond peak monsoon into early winter, surrounded by lush Western Ghats valleys and wildflower plateaus.'
                ),
                'latitude': 17.717600,
                'longitude': 73.806500,
                'visiting_hours': '7:00 AM to 5:30 PM (Daily)',
                'entry_fee': '₹30 nominal village eco-tourism entry fee',
                'estimated_cost_inr': 30,
                'accessibility_info': 'Accessible by road from Satara (~27 km via Kaas road) followed by a short forest trail.',
                'best_season': 'July to December',
                'travel_tips': 'Pair a morning visit to Vajrai Waterfall with an afternoon walk at nearby Kaas Plateau.',
                'nearby_attractions': 'Kaas Plateau, Kaas Lake, Thoseghar Waterfalls',
                'source_reference': 'Wikipedia & Satara District Gazetteer',
                'is_featured': False,
                'is_popular': False,
            },
            {
                'name': 'Sanjay Gandhi National Park',
                'category': 'Nature and Wildlife',
                'district': 'Mumbai',
                'short_description': 'Unique 87 sq km protected urban forest reserve in Mumbai housing the ancient rock-cut Kanheri Caves and rich wildlife.',
                'historical_background': (
                    'Originally established as Krishnagiri National Park in 1969 and renamed Sanjay Gandhi National Park in 1996, the reserve '
                    'protects a remarkable tract of tropical deciduous forest inside Mumbai\'s metropolitan boundary.'
                ),
                'cultural_importance': (
                    'Home to the 1st-century BCE–10th-century CE Kanheri Buddhist Caves, Tulsi and Vihar lakes, and free-ranging leopards and spotted deer.'
                ),
                'latitude': 19.214700,
                'longitude': 72.910600,
                'visiting_hours': '7:30 AM to 5:30 PM (Closed on Mondays)',
                'entry_fee': '₹85 (Adults) / ₹45 (Children) — Kanheri Caves & Safari charged separately',
                'estimated_cost_inr': 85,
                'accessibility_info': 'Main gate at Borivali East (~1 km from Borivali Railway Station & Western Express Highway).',
                'best_season': 'October to March (Also lush green July–September)',
                'travel_tips': 'Rent bicycles or use the park shuttle inside to reach Kanheri Caves comfortably.',
                'nearby_attractions': 'Kanheri Caves, Tulsi Lake, Global Vipassana Pagoda',
                'source_reference': 'Wikipedia & Maharashtra Forest Department',
                'is_featured': True,
                'is_popular': True,
            },
        ]

        for item in destinations_data:
            Destination.objects.get_or_create(
                name=item['name'],
                defaults={
                    'category': categories[item['category']],
                    'district': districts[item['district']],
                    'short_description': item['short_description'],
                    'historical_background': item['historical_background'],
                    'cultural_importance': item['cultural_importance'],
                    'latitude': item['latitude'],
                    'longitude': item['longitude'],
                    'visiting_hours': item['visiting_hours'],
                    'entry_fee': item['entry_fee'],
                    'estimated_cost_inr': item['estimated_cost_inr'],
                    'accessibility_info': item['accessibility_info'],
                    'best_season': item['best_season'],
                    'travel_tips': item['travel_tips'],
                    'nearby_attractions': item['nearby_attractions'],
                    'source_reference': item['source_reference'],
                    'is_featured': item['is_featured'],
                    'is_popular': item['is_popular'],
                },
            )

        # 5. Culture & Heritage Hub Articles
        articles_data = [
            {
                'title': 'Hill & Sea Forts: Engineering of the Maratha Empire',
                'topic': 'maratha_history',
                'summary': 'How Chhatrapati Shivaji Maharaj utilized Sahyadri topography and Konkan islands to build a resilient network of over 300 forts.',
                'content': (
                    'Forts (Gad-Kille) formed the backbone of Maratha governance and defense. Positioned along mountain passes '
                    '(Ghats) and coastal estuaries, hill forts like Raigad, Pratapgad, and Sinhagad combined natural cliff escarpments '
                    'with stepped stone bastions, concealed gateways (gomukhi darwaza), and rock-cut water cisterns.\n\n'
                    'Along the Arabian Sea, naval forts such as Sindhudurg and Vijaydurg were engineered with intertidal foundations '
                    'and hidden sea entrances to protect maritime trade and coastal sovereignty.'
                ),
                'references': 'Maharashtra State Gazetteers; Archaeological Survey of India records.',
            },
            {
                'title': 'Rock-Cut Architecture of Ajanta and Ellora',
                'topic': 'architecture',
                'summary': 'Tracing a millennium of Indian rock-cut craftsmanship from early Buddhist chaityas to the monolithic Kailasa Temple.',
                'content': (
                    'Carved top-down from living Deccan basalt, the caves of Ajanta and Ellora represent an extraordinary convergence '
                    'of sculpture, architecture, and mural art. At Ajanta, tempera paintings illuminate Buddhist Jataka narratives, '
                    'while Ellora\'s Cave 16 demonstrates subtractive monolithic engineering on a monumental scale.'
                ),
                'references': 'UNESCO World Heritage Centre; Archaeological Survey of India.',
            },
            {
                'title': 'Living Festivals & Folk Traditions of Maharashtra',
                'topic': 'festivals',
                'summary': 'From Ganeshotsav and Gudi Padwa to Lavani, Powada ballads, and Warkari Dindi processions.',
                'content': (
                    'Maharashtra\'s cultural calendar blends agrarian gratitude, Bhakti devotional traditions, and classical performing arts. '
                    'The annual Pandharpur Wari brings together lakhs of Warkaris singing abhangas of Sant Tukaram and Sant Dnyaneshwar, '
                    'while Powada ballads preserve heroic episodes of regional history through rhythmic oral storytelling.'
                ),
                'references': 'Department of Cultural Affairs, Government of Maharashtra.',
            },
            {
                'title': 'Chhatrapati Shivaji Maharaj & Rajmata Jijabai: Visionaries of Swarajya',
                'topic': 'personalities',
                'summary': 'How Rajmata Jijabai\'s mentorship at Pune and Shivneri shaped Chhatrapati Shivaji Maharaj\'s inclusive governance and administrative reforms.',
                'content': (
                    'Born at Shivneri Fort in 1630, Chhatrapati Shivaji Maharaj grew up under the guidance of Rajmata Jijabai and '
                    'entrusted administrators in the Pune region. Beyond military strategy, his governance emphasized the Ashtapradhan '
                    'council of eight ministers, fair agrarian revenue reforms, respect for local communities, and the promotion of '
                    'Marathi and Sanskrit administrative vocabulary through the Rajavyavahara Kosha.'
                ),
                'references': 'Wikipedia; Maharashtra State Gazetteers; Sabhasad Bakhar.',
            },
            {
                'title': 'Warli Art, Paithani Weaving & Lavani: Living Craft Traditions',
                'topic': 'traditions',
                'summary': 'Exploring Maharashtra\'s GI-tagged handloom heritage, tribal geometric murals, and vibrant folk performing arts.',
                'content': (
                    'From the white rice-paste geometric murals of the Warli community in Palghar–Thane to the shimmering handwoven '
                    'silk-and-zari Paithani sarees of Paithan and Yeola, Maharashtra\'s craft traditions reflect centuries of community '
                    'skill.\n\nIn performing arts, Lavani combines rhythmic dholki percussion with expressive storytelling, while Kolhapuri '
                    'chappals and Sawantwadi wooden toys continue to sustain artisan guilds across districts.'
                ),
                'references': 'Geographical Indications Registry (India); Department of Cultural Affairs, Maharashtra.',
            },
            {
                'title': 'Legends of Hirakani & Tanaji Malusare: Ballads of the Sahyadris',
                'topic': 'stories',
                'summary': 'Two enduring tales of courage from Raigad and Sinhagad forts celebrated in Marathi folklore and Powada ballads.',
                'content': (
                    'At Raigad Fort, the western cliff bastion named Hirakani Buruj commemorates a milkmaid who, locked inside the fort '
                    'after sunset gates closed, climbed down the sheer precipice to return to her infant child.\n\nAt Kondhana (later '
                    'named Sinhagad) in 1670, Subhedar Tanaji Malusare led a nocturnal ascent up the steep cliffside to recapture the '
                    'fortress—an episode immortalized in classical Powada folk ballads.'
                ),
                'references': 'Maharashtra District Gazetteers (Raigad & Pune); Marathi Powada Traditions.',
            },
            {
                'title': 'Preserving Maharashtra\'s Forts, Caves & Western Ghats Biodiversity',
                'topic': 'conservation',
                'summary': 'Why responsible tourism, ASI conservation guidelines, and community stewardship are vital for fragile heritage sites.',
                'content': (
                    'Maharashtra hosts UNESCO World Heritage sites such as Ajanta, Ellora, Elephanta, and the Western Ghats floral '
                    'plateaus including Kaas. Rising visitor footfall brings risks such as littering, graffiti on historic basalt walls, '
                    'and trampling of endemic monsoon flora.\n\nVisitors can actively protect these landmarks by carrying back all plastic '
                    'waste, avoiding flash photography inside painted caves, staying on marked trails, and respecting local forest advisories.'
                ),
                'references': 'Archaeological Survey of India (ASI); UNESCO World Heritage Centre; Maharashtra Forest Department.',
            },
            {
                'title': 'Hemadpanthi Temples & Wada Architecture of the Deccan',
                'topic': 'architecture',
                'summary': 'Dry-masonry basalt temples without mortar and courtyard-centered Maratha residential wadas.',
                'content': (
                    'Attributed to 13th-century Yadava minister Hemadri Pandit, Hemadpanthi temples across Maharashtra—such as '
                    'Amruteshwar at Ratanwadi and Gondeshwar at Sinnar—were built using interlocking black basalt blocks without mortar.\n\n'
                    'Later Maratha urban architecture evolved the Wada: multi-courtyard timber-and-stone residences featuring carved '
                    'teak pillars, defensive entrance gates (dindi darwaza), and passive natural ventilation suited to Deccan summers.'
                ),
                'references': 'Wikipedia; Archaeological Survey of India; Maharashtra State Gazetteers.',
            },
            {
                'title': 'The Maratha Navy: Guardians of the Konkan Coast',
                'topic': 'maratha_history',
                'summary': 'From Chhatrapati Shivaji Maharaj\'s coastal fleet to Kanhoji Angre\'s maritime command at Vijaydurg and Kolaba.',
                'content': (
                    'Recognizing the strategic importance of maritime trade and coastal defense, Chhatrapati Shivaji Maharaj established '
                    'a dedicated naval fleet in the mid-17th century, anchored by sea forts at Sindhudurg, Vijaydurg, and Suvarnadurg.\n\n'
                    'Under Admiral Kanhoji Angre in the early 18th century, the Maratha Navy utilized agile gurabs and galbats suited '
                    'to shallow Konkan waters to safeguard coastal sovereignty along the western seaboard.'
                ),
                'references': 'Wikipedia; Indian Navy Maritime Heritage Records; Maharashtra Gazetteers.',
            },
        ]
        article_covers = {
            'Hill & Sea Forts: Engineering of the Maratha Empire': 'destinations/covers/raigad-fort.jpg',
            'Rock-Cut Architecture of Ajanta and Ellora': 'destinations/covers/ellora_caves.jpg',
            'Living Festivals & Folk Traditions of Maharashtra': 'destinations/covers/kolhapur-mahalaxmi-temple.jpg',
            'Chhatrapati Shivaji Maharaj & Rajmata Jijabai: Visionaries of Swarajya': 'destinations/covers/shivneri-fort.jpg',
            'Warli Art, Paithani Weaving & Lavani: Living Craft Traditions': 'destinations/covers/kala-ghoda-art-precinct.jpg',
            'Legends of Hirakani & Tanaji Malusare: Ballads of the Sahyadris': 'destinations/covers/sinhagad-fort.jpg',
            'Preserving Maharashtra\'s Forts, Caves & Western Ghats Biodiversity': 'destinations/covers/kaas-plateau.jpg',
            'Hemadpanthi Temples & Wada Architecture of the Deccan': 'destinations/covers/shaniwar-wada.jpg',
            'The Maratha Navy: Guardians of the Konkan Coast': 'destinations/covers/sindhudurg-fort.jpg',
        }
        for art in articles_data:
            obj, _ = HeritageArticle.objects.get_or_create(title=art['title'], defaults=art)
            cov = article_covers.get(art['title'])
            if cov and not obj.cover_image:
                obj.cover_image = cov
                obj.save(update_fields=['cover_image'])

        # 6. Visitor Information & Resources
        resources_data = [
            ('Carry Reusable Water & Sun Protection on Fort Treks', 'guideline', 'Many Sahyadri forts have limited shade and steep stone steps. Carry at least 2 liters of water and wear gripped trekking shoes.', '', '', 1),
            ('Monsoon Safety Advisory (June–September)', 'safety', 'Heavy rainfall causes slippery basalt steps, sudden fog, and strong currents near waterfalls. Check local weather warnings before trekking.', '', '', 1),
            ('Leave No Trace & Monument Preservation', 'responsible_tourism', 'Do not litter, scribble on historic walls, or disturb wildlife. Respect ASI photography rules inside painted caves.', '', '', 1),
            ('State Transport (MSRTC) & Rail Connectivity', 'transport', 'MSRTC buses connect major district hubs to fort base villages. Central and Konkan Railway routes serve Pune, Chhatrapati Sambhajinagar, Kolhapur, and Malvan.', '', '', 1),
            ('MTDC Resorts & Homestays', 'accommodation', 'Maharashtra Tourism Development Corporation (MTDC) operates resorts near major heritage hubs including Ajanta, Ellora, Mahabaleshwar, and Tarkarli.', '', '', 1),
            ('Maharashtra Tourism Official Portal', 'official_link', 'Official destination updates, registered guides, and MTDC bookings.', 'https://www.maharashtratourism.gov.in/', '', 1),
            ('National Emergency Helpline (India)', 'emergency', 'Unified emergency response for police, fire, and medical assistance across Maharashtra.', '', '112', 1),
            ('Tourist Helpline (Ministry of Tourism)', 'emergency', '24x7 multilingual tourist helpline for travelers in India.', '', '1800-11-1363', 2),
            ('Are all visiting hours and entry fees verified?', 'faq', 'We only display verified hours and fees. Where official rates or timings vary or are unavailable, the platform clearly states "Information not available".', '', '', 1),
            ('Do I need an account to plan an itinerary?', 'faq', 'You can test the Smart Itinerary Planner without signing in, and create a free account to save, edit, and revisit your itineraries anytime.', '', '', 2),
        ]
        for title, rtype, content, url, contact, order in resources_data:
            VisitorResource.objects.get_or_create(
                title=title,
                defaults={
                    'resource_type': rtype,
                    'content': content,
                    'external_url': url,
                    'contact_info': contact,
                    'display_order': order,
                },
            )

        # 7. Create demo users (admin & explorer) if they do not exist
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@maharashtrahub.local', 'Admin@12345')
            self.stdout.write(self.style.WARNING('Created demo superuser: admin / Admin@12345'))

        explorer_user, created_exp = User.objects.get_or_create(
            username='explorer',
            defaults={'email': 'explorer@maharashtrahub.local', 'first_name': 'Aarav', 'last_name': 'Deshmukh'},
        )
        if created_exp:
            explorer_user.set_password('Explorer@12345')
            explorer_user.save()

        # 8. Seed sample approved reviews for flagship destinations
        sample_reviews = [
            ('Raigad Fort', 5, 'Unmatched Maratha Heritage', 'Take the early morning ropeway or climb from Pachad. The Rajbhavan ruins, Takmak Tok, and Jagadishwar Temple carry extraordinary history.'),
            ('Ajanta Caves', 5, 'Timeless Frescoes & Sculptures', 'Cave 1, Cave 2, and Cave 16 are breathtaking. Use the shuttle from the visitor center and carry water.'),
            ('Ellora Caves', 5, 'Kailasa Temple is a Marvel', 'Standing in the courtyard of Cave 16 carved top-down out of a single basalt rock is unforgettable. Plan at least half a day.'),
            ('Kalu Waterfall', 5, 'Dramatic Monsoon Cascade', 'Visited in August from Khireshwar—the multi-tiered drops and misty valley views around Malshej Ghat are stunning. Wear good trekking shoes.'),
            ('Shaniwar Wada', 4, 'Historic Heart of Pune', 'Impressive stone ramparts and Dilli Darwaza right in central Pune. Evening visit is great for photography.'),
            ('Kolhapur Mahalaxmi Temple', 5, 'Intricate Hemadpanthi Architecture', 'Peaceful morning darshan and remarkable black-stone carvings throughout the courtyard.'),
        ]
        for dest_name, rating, title, comment in sample_reviews:
            dest_obj = Destination.objects.filter(name=dest_name).first()
            if dest_obj:
                DestinationReview.objects.get_or_create(
                    destination=dest_obj,
                    user=explorer_user,
                    defaults={
                        'rating': rating,
                        'title': title,
                        'comment': comment,
                        'status': 'approved',
                    },
                )

        self.stdout.write(self.style.SUCCESS('Seed data populated successfully!'))
