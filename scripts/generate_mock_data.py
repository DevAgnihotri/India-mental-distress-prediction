"""Regenerates the synthetic India district dataset (seeded, reproducible). Run from the repo root."""
import numpy as np, pandas as pd

rng = np.random.default_rng(2026)

# state: (name, abbr, census_code, pop_2011_millions, dev, (lat, lon, dlat, dlon), districts)
S = {}
def add(name, ab, code, pop, dev, geo, dist):
    S[ab] = dict(name=name, code=code, pop=pop, dev=dev, geo=geo, dist=[d.strip() for d in dist.split(",")])

add("Uttar Pradesh","UP",9,199.8,-0.6,(26.8,80.9,2.2,3.2),
"Agra, Aligarh, Prayagraj, Ambedkar Nagar, Amethi, Amroha, Auraiya, Ayodhya, Azamgarh, Baghpat, Bahraich, Ballia, Balrampur, Banda, Barabanki, Bareilly, Basti, Bhadohi, Bijnor, Budaun, Bulandshahr, Chandauli, Chitrakoot, Deoria, Etah, Etawah, Farrukhabad, Fatehpur, Firozabad, Gautam Buddha Nagar, Ghaziabad, Ghazipur, Gonda, Gorakhpur, Hamirpur, Hapur, Hardoi, Hathras, Jalaun, Jaunpur, Jhansi, Kannauj, Kanpur Dehat, Kanpur Nagar, Kasganj, Kaushambi, Kushinagar, Lakhimpur Kheri, Lalitpur, Lucknow, Maharajganj, Mahoba, Mainpuri, Mathura, Mau, Meerut, Mirzapur, Moradabad, Muzaffarnagar, Pilibhit, Pratapgarh, Raebareli, Rampur, Saharanpur, Sambhal, Sant Kabir Nagar, Shahjahanpur, Shamli, Shravasti, Siddharthnagar, Sitapur, Sonbhadra, Sultanpur, Unnao, Varanasi")
add("Maharashtra","MH",27,112.4,0.45,(19.0,75.5,2.5,3.5),
"Ahmednagar, Akola, Amravati, Chhatrapati Sambhajinagar, Beed, Bhandara, Buldhana, Chandrapur, Dhule, Gadchiroli, Gondia, Hingoli, Jalgaon, Jalna, Kolhapur, Latur, Mumbai City, Mumbai Suburban, Nagpur, Nanded, Nandurbar, Nashik, Dharashiv, Palghar, Parbhani, Pune, Raigad, Ratnagiri, Sangli, Satara, Sindhudurg, Solapur, Thane, Wardha, Washim, Yavatmal")
add("Bihar","BR",10,104.1,-0.9,(25.7,85.6,1.0,1.8),
"Araria, Arwal, Aurangabad, Banka, Begusarai, Bhagalpur, Bhojpur, Buxar, Darbhanga, East Champaran, Gaya, Gopalganj, Jamui, Jehanabad, Kaimur, Katihar, Khagaria, Kishanganj, Lakhisarai, Madhepura, Madhubani, Munger, Muzaffarpur, Nalanda, Nawada, Patna, Purnia, Rohtas, Saharsa, Samastipur, Saran, Sheikhpura, Sheohar, Sitamarhi, Siwan, Supaul, Vaishali, West Champaran")
add("West Bengal","WB",19,91.3,0.1,(23.5,87.8,1.8,1.2),
"Alipurduar, Bankura, Birbhum, Cooch Behar, Dakshin Dinajpur, Darjeeling, Hooghly, Howrah, Jalpaiguri, Jhargram, Kalimpong, Kolkata, Malda, Murshidabad, Nadia, North 24 Parganas, Paschim Bardhaman, Paschim Medinipur, Purba Bardhaman, Purba Medinipur, Purulia, South 24 Parganas, Uttar Dinajpur")
add("Madhya Pradesh","MP",23,72.6,-0.4,(23.5,78.0,2.0,3.5),
"Agar Malwa, Alirajpur, Anuppur, Ashoknagar, Balaghat, Barwani, Betul, Bhind, Bhopal, Burhanpur, Chhatarpur, Chhindwara, Damoh, Datia, Dewas, Dhar, Dindori, Guna, Gwalior, Harda, Indore, Jabalpur, Jhabua, Katni, Khandwa, Khargone, Mandla, Mandsaur, Morena, Narsinghpur, Neemuch, Niwari, Panna, Raisen, Rajgarh, Ratlam, Rewa, Sagar, Satna, Sehore, Seoni, Shahdol, Shajapur, Sheopur, Shivpuri, Sidhi, Singrauli, Tikamgarh, Ujjain, Umaria, Vidisha, Maihar, Pandhurna, Mauganj")
add("Tamil Nadu","TN",33,72.1,0.7,(11.0,78.4,1.8,1.5),
"Ariyalur, Chengalpattu, Chennai, Coimbatore, Cuddalore, Dharmapuri, Dindigul, Erode, Kallakurichi, Kancheepuram, Kanniyakumari, Karur, Krishnagiri, Madurai, Mayiladuthurai, Nagapattinam, Namakkal, Nilgiris, Perambalur, Pudukkottai, Ramanathapuram, Ranipet, Salem, Sivaganga, Tenkasi, Thanjavur, Theni, Thoothukudi, Tiruchirappalli, Tirunelveli, Tirupathur, Tiruppur, Tiruvallur, Tiruvannamalai, Tiruvarur, Vellore, Viluppuram, Virudhunagar")
add("Rajasthan","RJ",8,68.5,-0.2,(26.5,74.0,2.8,3.0),
"Ajmer, Alwar, Banswara, Baran, Barmer, Bharatpur, Bhilwara, Bikaner, Bundi, Chittorgarh, Churu, Dausa, Dholpur, Dungarpur, Hanumangarh, Jaipur, Jaisalmer, Jalore, Jhalawar, Jhunjhunu, Jodhpur, Karauli, Kota, Nagaur, Pali, Pratapgarh, Rajsamand, Sawai Madhopur, Sikar, Sirohi, Sri Ganganagar, Tonk, Udaipur, Balotra, Beawar, Deeg")
add("Karnataka","KA",29,61.1,0.5,(14.5,76.0,2.5,1.7),
"Bagalkot, Ballari, Belagavi, Bengaluru Rural, Bengaluru Urban, Bidar, Chamarajanagar, Chikkaballapur, Chikkamagaluru, Chitradurga, Dakshina Kannada, Davanagere, Dharwad, Gadag, Hassan, Haveri, Kalaburagi, Kodagu, Kolar, Koppal, Mandya, Mysuru, Raichur, Ramanagara, Shivamogga, Tumakuru, Udupi, Uttara Kannada, Vijayanagara, Vijayapura, Yadgir")
add("Gujarat","GJ",24,60.4,0.35,(22.8,71.5,1.8,2.8),
"Ahmedabad, Amreli, Anand, Aravalli, Banaskantha, Bharuch, Bhavnagar, Botad, Chhota Udaipur, Dahod, Dang, Devbhoomi Dwarka, Gandhinagar, Gir Somnath, Jamnagar, Junagadh, Kheda, Kutch, Mahisagar, Mehsana, Morbi, Narmada, Navsari, Panchmahal, Patan, Porbandar, Rajkot, Sabarkantha, Surat, Surendranagar, Tapi, Vadodara, Valsad")
add("Andhra Pradesh","AP",28,49.4,0.4,(15.5,79.5,2.2,2.2),
"Srikakulam, Parvathipuram Manyam, Vizianagaram, Visakhapatnam, Alluri Sitharama Raju, Anakapalli, Kakinada, East Godavari, Konaseema, Eluru, West Godavari, NTR, Krishna, Palnadu, Guntur, Bapatla, Prakasam, Nellore, Kurnool, Nandyal, Anantapur, Sri Sathya Sai, YSR Kadapa, Annamayya, Chittoor, Tirupati")
add("Odisha","OR",21,41.97,-0.1,(20.5,84.5,1.8,2.0),
"Angul, Balangir, Balasore, Bargarh, Bhadrak, Boudh, Cuttack, Deogarh, Dhenkanal, Gajapati, Ganjam, Jagatsinghpur, Jajpur, Jharsuguda, Kalahandi, Kandhamal, Kendrapara, Kendujhar, Khordha, Koraput, Malkangiri, Mayurbhanj, Nabarangpur, Nayagarh, Nuapada, Puri, Rayagada, Sambalpur, Subarnapur, Sundargarh")
add("Telangana","TS",36,35.19,0.5,(17.9,79.2,1.2,1.5),
"Adilabad, Bhadradri Kothagudem, Hanumakonda, Hyderabad, Jagtial, Jangaon, Jayashankar Bhupalpally, Jogulamba Gadwal, Kamareddy, Karimnagar, Khammam, Kumuram Bheem Asifabad, Mahabubabad, Mahabubnagar, Mancherial, Medak, Medchal-Malkajgiri, Mulugu, Nagarkurnool, Nalgonda, Narayanpet, Nirmal, Nizamabad, Peddapalli, Rajanna Sircilla, Rangareddy, Sangareddy, Siddipet, Suryapet, Vikarabad, Wanaparthy, Warangal, Yadadri Bhuvanagiri")
add("Kerala","KL",32,33.4,1.0,(10.2,76.4,1.5,0.6),
"Thiruvananthapuram, Kollam, Pathanamthitta, Alappuzha, Kottayam, Idukki, Ernakulam, Thrissur, Palakkad, Malappuram, Kozhikode, Wayanad, Kannur, Kasaragod")
add("Jharkhand","JH",20,33.0,-0.6,(23.6,85.3,1.0,1.4),
"Bokaro, Chatra, Deoghar, Dhanbad, Dumka, East Singhbhum, Garhwa, Giridih, Godda, Gumla, Hazaribagh, Jamtara, Khunti, Koderma, Latehar, Lohardaga, Pakur, Palamu, Ramgarh, Ranchi, Sahibganj, Seraikela Kharsawan, Simdega, West Singhbhum")
add("Assam","AS",18,31.2,-0.1,(26.2,92.8,0.8,2.0),
"Baksa, Barpeta, Biswanath, Bongaigaon, Cachar, Charaideo, Chirang, Darrang, Dhemaji, Dhubri, Dibrugarh, Dima Hasao, Goalpara, Golaghat, Hailakandi, Hojai, Jorhat, Kamrup, Kamrup Metropolitan, Karbi Anglong, Sribhumi, Kokrajhar, Lakhimpur, Majuli, Morigaon, Nagaon, Nalbari, Sivasagar, Sonitpur, South Salmara-Mankachar, Tinsukia, Udalguri, West Karbi Anglong, Bajali, Tamulpur")
add("Punjab","PB",3,27.7,0.7,(30.9,75.4,0.8,0.8),
"Amritsar, Barnala, Bathinda, Faridkot, Fatehgarh Sahib, Fazilka, Ferozepur, Gurdaspur, Hoshiarpur, Jalandhar, Kapurthala, Ludhiana, Malerkotla, Mansa, Moga, Mohali, Muktsar, Pathankot, Patiala, Rupnagar, Sangrur, Shahid Bhagat Singh Nagar, Tarn Taran")
add("Chhattisgarh","CG",22,25.5,-0.2,(21.3,82.0,2.0,1.4),
"Balod, Baloda Bazar, Balrampur, Bastar, Bemetara, Bijapur, Bilaspur, Dantewada, Dhamtari, Durg, Gariaband, Gaurela-Pendra-Marwahi, Janjgir-Champa, Jashpur, Kabirdham, Kanker, Kondagaon, Korba, Koriya, Mahasamund, Mungeli, Narayanpur, Raigarh, Raipur, Rajnandgaon, Sukma, Surajpur, Surguja, Manendragarh, Mohla-Manpur, Sarangarh-Bilaigarh, Khairagarh, Sakti")
add("Haryana","HR",6,25.4,0.4,(29.0,76.1,0.9,0.8),
"Ambala, Bhiwani, Charkhi Dadri, Faridabad, Fatehabad, Gurugram, Hisar, Jhajjar, Jind, Kaithal, Karnal, Kurukshetra, Mahendragarh, Nuh, Palwal, Panchkula, Panipat, Rewari, Rohtak, Sirsa, Sonipat, Yamunanagar")
add("Delhi","DL",7,16.8,0.7,(28.6,77.2,0.2,0.15),
"Central Delhi, East Delhi, New Delhi, North Delhi, North East Delhi, North West Delhi, Shahdara, South Delhi, South East Delhi, South West Delhi, West Delhi")
add("Jammu & Kashmir","JK",1,12.27,0.3,(33.8,75.0,1.2,1.5),
"Anantnag, Bandipora, Baramulla, Budgam, Doda, Ganderbal, Jammu, Kathua, Kishtwar, Kulgam, Kupwara, Poonch, Pulwama, Rajouri, Ramban, Reasi, Samba, Shopian, Srinagar, Udhampur")
add("Uttarakhand","UK",5,10.1,0.3,(30.1,79.1,0.7,1.0),
"Almora, Bageshwar, Chamoli, Champawat, Dehradun, Haridwar, Nainital, Pauri Garhwal, Pithoragarh, Rudraprayag, Tehri Garhwal, Udham Singh Nagar, Uttarkashi")
add("Himachal Pradesh","HP",2,6.86,0.8,(31.9,77.2,0.7,0.9),
"Bilaspur, Chamba, Hamirpur, Kangra, Kinnaur, Kullu, Lahaul and Spiti, Mandi, Shimla, Sirmaur, Solan, Una")
add("Tripura","TR",16,3.67,0.2,(23.8,91.7,0.4,0.3),
"Dhalai, Gomati, Khowai, North Tripura, Sepahijala, South Tripura, Unakoti, West Tripura")
add("Meghalaya","ML",17,2.97,-0.1,(25.5,91.3,0.3,1.0),
"East Garo Hills, East Jaintia Hills, East Khasi Hills, Eastern West Khasi Hills, North Garo Hills, Ri Bhoi, South Garo Hills, South West Garo Hills, South West Khasi Hills, West Garo Hills, West Jaintia Hills, West Khasi Hills")
add("Manipur","MN",14,2.86,0.1,(24.8,93.9,0.5,0.4),
"Bishnupur, Chandel, Churachandpur, Imphal East, Imphal West, Jiribam, Kakching, Kamjong, Kangpokpi, Noney, Pherzawl, Senapati, Tamenglong, Tengnoupal, Thoubal, Ukhrul")
add("Nagaland","NL",13,1.98,0.0,(26.0,94.4,0.5,0.4),
"Chumoukedima, Dimapur, Kiphire, Kohima, Longleng, Mokokchung, Mon, Niuland, Noklak, Peren, Phek, Shamator, Tseminyu, Tuensang, Wokha, Zunheboto")
add("Goa","GA",30,1.46,0.9,(15.4,74.0,0.2,0.15),"North Goa, South Goa")
add("Arunachal Pradesh","AR",12,1.38,0.0,(28.0,94.6,0.8,2.0),
"Tawang, West Kameng, East Kameng, Papum Pare, Kurung Kumey, Kra Daadi, Lower Subansiri, Upper Subansiri, West Siang, East Siang, Siang, Upper Siang, Lower Siang, Lower Dibang Valley, Dibang Valley, Anjaw, Lohit, Namsai, Changlang, Tirap, Longding, Lepa Rada, Pakke Kessang, Shi Yomi, Kamle")
add("Puducherry","PY",34,1.25,0.6,(11.9,79.8,0.3,0.3),"Karaikal, Mahe, Puducherry, Yanam")
add("Mizoram","MZ",15,1.10,0.5,(23.3,92.8,0.8,0.3),
"Aizawl, Champhai, Hnahthial, Khawzawl, Kolasib, Lawngtlai, Lunglei, Mamit, Saiha, Saitual, Serchhip")
add("Chandigarh","CH",4,1.06,0.8,(30.73,76.78,0.04,0.04),"Chandigarh")
add("Sikkim","SK",11,0.61,0.6,(27.5,88.5,0.3,0.2),
"East Sikkim, North Sikkim, South Sikkim, West Sikkim, Pakyong, Soreng")
add("Dadra & Nagar Haveli and Daman & Diu","DD",26,0.59,0.3,(20.4,72.9,0.5,0.3),
"Dadra and Nagar Haveli, Daman, Diu")
add("Andaman & Nicobar Islands","AN",35,0.38,0.5,(11.7,92.7,1.2,0.2),
"Nicobars, North and Middle Andaman, South Andaman")
add("Ladakh","LA",37,0.27,0.3,(34.5,77.5,1.0,1.5),"Kargil, Leh")
add("Lakshadweep","LD",31,0.064,0.6,(10.6,72.6,0.6,0.2),"Lakshadweep")

SUICIDE = dict(AN=40,SK=35,KL=28,PY=30,CG=27,TN=26,TS=26,KA=20,MH=17,MP=16,DL=10,WB=14,GJ=11,AP=11,HR=12,
               PB=4,RJ=5,UK=8,OR=12,AS=9,JH=5,UP=2.5,BR=1.2,HP=8,JK=3,TR=14,ML=6,MN=2,NL=1.5,MZ=6,AR=8,
               GA=18,CH=8,DD=12,LD=3,LA=3)

METROS = set("""Mumbai|Bangalore|Ahmadabad|Allahabad|Gurgaon|Kolkata|Hyderabad|Delhi|Lucknow|Kanpur Nagar|Pune|Nagpur|Jaipur|Indore|Bhopal|Patna|Surat|Mumbai City|Mumbai Suburban|Thane|Pune|Nagpur|Nashik|Chennai|Coimbatore|Bengaluru Urban|Hyderabad|Medchal-Malkajgiri|Rangareddy|Ahmedabad|Surat|Vadodara|Rajkot|Kolkata|Howrah|North 24 Parganas|Lucknow|Kanpur Nagar|Ghaziabad|Gautam Buddha Nagar|Agra|Varanasi|Prayagraj|Meerut|Jaipur|Indore|Bhopal|Patna|Ludhiana|Amritsar|Gurugram|Faridabad|Chandigarh|Dehradun|Visakhapatnam|Ernakulam|Thiruvananthapuram|Kozhikode|Raipur|Ranchi|Dhanbad|Kamrup Metropolitan|Srinagar|Jammu|Puducherry|Central Delhi|East Delhi|New Delhi|North Delhi|North East Delhi|North West Delhi|Shahdara|South Delhi|South East Delhi|South West Delhi|West Delhi|Aizawl|Imphal West|Kohima|Dimapur|North Goa""".split("|"))

# ---- district skeleton: real district names, codes and centroids come from the boundary file ----
IDX = pd.read_csv("data/geo/district_index.csv")
rows = []
for ab, s in S.items():
    sub = IDX[IDX.abbr == ab].reset_index(drop=True)
    n = len(sub)
    share = rng.lognormal(0, 0.45, n)
    urban = np.array([1.0 if d in METROS else rng.uniform(0.05, 0.35) for d in sub.district])
    share = share * np.where(urban > 0.9, 1.8, 1.0)
    pop = share / share.sum() * s["pop"] * 1e6 * 1.12
    if n >= 5:
        pop = np.minimum(pop, min(13e6, 2.6 * s["pop"] * 1e6 * 1.12 / n))
    for i, r in sub.iterrows():
        rows.append(dict(ab=ab, state=s["name"], dist=r.district, code=int(r.code), pop=int(max(pop[i], 5000)),
                         urban=urban[i], lat=float(r.lat), lon=float(r.lon), dev_s=s["dev"]))
D = pd.DataFrame(rows)
D["dev"] = D.dev_s + rng.normal(0, 0.30, len(D)) + 0.5 * (D.urban - D.urban.mean())
D["dev"] -= np.average(D.dev, weights=D["pop"])            # centre so national avg ~ anchor
D["dev"] = D["dev"].clip(-1.8, 1.8)

# state-level random shocks per measure
def shocks(sd): return {ab: rng.normal(0, sd) for ab in S}

# (category, measure, unit, type, anchor, scale, state_sd, dist_sd, lo, hi, n_lo, n_hi)
M = [
 ("Health Outcomes","Adults with high blood pressure","%","Prevalence",22,3.5,2.0,2.2,8,45,500,1100),
 ("Health Outcomes","Adults with high blood sugar level","%","Prevalence",14,3.0,1.5,1.8,4,32,500,1100),
 ("Health Outcomes","Adults who are overweight or obese","%","Prevalence",24,7.0,2.5,3.2,8,60,500,1100),
 ("Health Services","Institutional births","%","Prevalence",90.6,6.0,3.0,3.0,50,100,250,800),
 ("Health Services","Births attended by skilled health personnel","%","Prevalence",91.3,5.0,3.0,3.0,50,100,250,800),
 ("Health Services","Mothers with 4+ antenatal care visits","%","Prevalence",65.2,14,8,7,15,98,200,700),
 ("Health Services","Households with health insurance coverage","%","Prevalence",60.2,12,14,9,8,99,600,1100),
 ("Health Services","Caesarean section births","%","Prevalence",27.2,9,8,5,4,70,250,800),
 ("Health Services","Currently using any family planning method","%","Prevalence",69.1,7,5,4,25,90,400,900),
 ("Nutrition","Children under 5 who are stunted","%","Prevalence",29.3,-8,4,4.5,8,55,250,700),
 ("Nutrition","Children under 5 who are severely wasted","%","Prevalence",5.2,-1.5,1.2,1.3,0.5,16,250,700),
 ("Nutrition","Children breastfed within one hour of birth","%","Prevalence",50.1,8,9,7,10,90,200,600),
 ("Living Conditions","Households with electricity","%","Prevalence",98.3,2.5,1.5,1.5,75,100,600,1100),
 ("Living Conditions","Households with improved sanitation facility","%","Prevalence",70,14,8,7,25,100,600,1100),
 ("Living Conditions","Households using clean cooking fuel","%","Prevalence",58.6,22,10,8,8,99,600,1100),
 ("Living Conditions","Households with improved drinking water source","%","Prevalence",96.5,2.0,1.5,1.5,80,100,600,1100),
 ("Health Risk Behaviors","Men aged 15+ who consume alcohol","%","Prevalence",18,0,6,3,1,55,300,700),
 ("Economic & Empowerment","Women with a bank or savings account they use","%","Prevalence",89.0,6,4,3.5,45,100,500,1100),
 ("Economic & Empowerment","Women with own mobile phone","%","Prevalence",63.6,16,9,7,20,97,500,1100),
 ("Economic & Empowerment","Women who have ever used the internet","%","Prevalence",64.3,18,10,8,15,98,500,1100),
 ("Economic & Empowerment","Women who ever attended school","%","Prevalence",73.7,12,7,6,30,99,500,1100),
 ("Economic & Empowerment","Women aged 20-24 married before age 18","%","Prevalence",20,-8,6,5,1,55,150,500),
 ("Economic & Empowerment","Unemployment rate (age 15+)","%","Rate",3.2,0.8,1.0,1.0,0.3,12,0,0),
 ("Health Risk Behaviors","Men aged 15+ who use any tobacco","%","Prevalence",35,-5,6,4,5,75,300,700),
 ("Mental Health","Suicide rate","per lakh population","Rate",0,0,0,0,0.3,60,0,0),
 ("Mental Health","Adults with any mental disorder","%","Modeled estimate",10.6,0.8,2.5,1.2,3,25,0,0),
 ("Mental Health","Depression among adults","%","Modeled estimate",3.2,0.2,0.8,0.5,0.5,12,0,0),
 ("Mental Health","Frequent mental distress among adults","%","Modeled estimate",12,0,0,0,3,35,0,0),
]
assert len(M) == 28

out = []
dep_vals = None
for (cat, meas, unit, typ, anc, scale, ssd, dsd, lo, hi, nlo, nhi) in M:
    sh = shocks(ssd) if ssd else {}
    N = len(D)
    if meas == "Suicide rate":
        base = D.ab.map(SUICIDE).values
        v = base * rng.lognormal(0, 0.35, N)
    elif meas == "Frequent mental distress among adults":
        v = 12 + 1.0 * (dep_vals - 3.2) - 1.5 * D.dev.values + rng.normal(0, 1.2, N)
    else:
        v = anc + scale * D.dev.values + D.ab.map(sh).values + rng.normal(0, dsd, N)
    v = np.clip(v, lo, hi)
    if meas == "Depression among adults":
        dep_vals = v.copy()
    # confidence interval
    if meas == "Suicide rate":
        cnt = np.maximum(v * D["pop"].values / 1e5, 1)
        se = v / np.sqrt(cnt)
    elif unit == "%" and nlo > 0:
        n = rng.integers(nlo, nhi, N) * np.sqrt(np.clip(D["pop"].values / 1.5e6, 0.5, 1.6))
        p = v / 100
        se = 100 * np.sqrt(p * (1 - p) / n) * np.sqrt(1.6)
    elif meas == "Unemployment rate (age 15+)":
        se = rng.uniform(0.3, 0.9, N)
    elif meas == "Frequent mental distress among adults":
        se = rng.uniform(0.9, 1.6, N)
    else:
        se = rng.uniform(0.6, 1.1, N)
    clo = np.clip(v - 1.96 * se, 0, 100 if unit == "%" else None)
    chi = np.clip(v + 1.96 * se, 0, 100 if unit == "%" else None)
    # missingness: more likely in small districts
    pm = 0.03 + 0.12 * (D["pop"].values < 3e5)
    pm = np.where(D.groupby("ab").ab.transform("size").values <= 3, 0.0, pm)   # tiny UTs keep complete data
    miss = rng.random(N) < pm
    df = pd.DataFrame(dict(
        StateName=D.state, StateCode=D.ab, DistrictName=D.dist, DistrictCode=D.code,
        Category=cat, Measure=meas, Data_Value_Unit=unit, Data_Value_Type=typ,
        Data_Value=np.where(miss, np.nan, np.round(v, 1)),
        Low_Confidence_Limit=np.where(miss, np.nan, np.round(clo, 1)),
        High_Confidence_Limit=np.where(miss, np.nan, np.round(chi, 1)),
        TotalPopulation=D["pop"].values,
        Geolocation=[f"POINT ({lo_:.4f} {la_:.4f})" for lo_, la_ in zip(D.lon, D.lat)],
    ))
    out.append(df)

big = pd.concat(out, ignore_index=True)
measure_order = {m[1]: i for i, m in enumerate(M)}
big["_o"] = big.Measure.map(measure_order)
big = big.sort_values(["StateName", "DistrictCode", "_o"]).drop(columns="_o").reset_index(drop=True)

# ---- small version: 82 districts x 28 measures = 2132 rows, stratified by state ----
counts = D.groupby("ab").size()
target = 76
alloc = pd.Series(1, index=counts.index)
rest = target - len(counts)
quota = counts / counts.sum() * rest
alloc += np.floor(quota).astype(int)
rem = target - alloc.sum()
alloc.loc[(quota - np.floor(quota)).sort_values(ascending=False).index[:rem]] += 1
alloc = np.minimum(alloc, counts)
while alloc.sum() < target:
    cand = (counts - alloc)[(counts - alloc) > 0]
    alloc.loc[cand.index[np.argmax(cand.values)]] += 1
picked = []
for ab, k in alloc.items():
    codes = D[D.ab == ab].code.values
    picked += list(rng.choice(codes, size=int(k), replace=False))
small = big[big.DistrictCode.isin(picked)].reset_index(drop=True)

big.to_csv("data/india_mock_health_dataset_20k.csv", index=False)
small.to_csv("data/india_mock_health_dataset_2132.csv", index=False)

print("districts", len(D), "| big rows", len(big), "| small rows", len(small), "| small districts", small.DistrictCode.nunique())
