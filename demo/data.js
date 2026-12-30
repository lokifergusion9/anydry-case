// All names, phone numbers and store locations are made up. Coordinates are approximate.
const STORES = {
  "Sector 45": [28.446, 77.066], "Sector 14": [28.472, 77.045], "Sector 56": [28.424, 77.098],
  "Sohna Road": [28.412, 77.043], "DLF Phase 4": [28.466, 77.086]
};
const AREAS = {
  ...STORES, "Sector 40": [28.452, 77.055], "Sector 46": [28.437, 77.061], "Sector 52": [28.441, 77.082],
  "Sector 31": [28.452, 77.047], "Wazirabad": [28.437, 77.085], "Jharsa": [28.450, 77.049],
  "Sector 57": [28.420, 77.078], "Badshahpur": [28.393, 77.047], "Sikanderpur": [28.481, 77.094],
  "Palam Vihar": [28.508, 77.032], "Manesar": [28.357, 76.938], "Noida": [28.570, 77.320]
};
// time, source, name, phone, area, message, correct type (used when a human has to check), status, extra fields
const ENTRIES = [
["28 Dec 09:05","WhatsApp","Ritu Malhotra","9000000001","Sector 45","Pickup chahiye, 4 shirts","Pickup","Closed"],
["28 Dec 09:12","Phone call","Aman Bedi","+91 90000 00002","Sector 14","Please collect 2 suits today","Pickup","Closed"],
["28 Dec 09:20","WhatsApp","Ramesh Lal","9000000003","Jharsa","Washerman hoon, 6 saal ka kaam","Job applicant","Open",{skill:"Washerman",exp:6,avail:"Now"}],
["28 Dec 09:31","Franchise portal","Deepak Suri","9000000004","Noida","Interested, please share details","Franchise lead","Open",{city:"Noida",budget:"15-20 lakh"}],
["28 Dec 09:44","WhatsApp","Neha Kapoor","9000000005","Sector 56","Shirt pe daag reh gaya","Complaint","Open"],
["28 Dec 10:02","Phone call","Sunil Packaging","9000000006","Manesar","We supply hangers and covers","Vendor","Open",{product:"Hangers, covers"}],
["28 Dec 10:15","Walk-in","Mohan Kumar","9000000007","Sector 46","Looking for washerman job, 4 years experience","Job applicant","Open",{skill:"Washerman",exp:4,avail:"Now"}],
["28 Dec 10:22","Google ads","Priya Nair","9000000008","Sector 52","Need dry clean pickup for saree","Pickup","Closed"],
["28 Dec 10:40","WhatsApp","Ritu Malhotra","090000 00001","Sector 45","One shirt is missing from my order","Complaint","Open"],
["28 Dec 11:05","Phone call","Shyam Babu","9000000009","Wazirabad","Dhobi ka kaam chahiye, 8 saal experience","Job applicant","Open",{skill:"Washerman",exp:8,avail:"Now"}],
["28 Dec 11:18","Meta ads","Karan Mehta","9000000010","Sector 57","What is the franchise cost?","Franchise lead","Open",{city:"Gurugram",budget:"10-15 lakh"}],
["28 Dec 11:30","WhatsApp","Col. Arora","9000000011","Sector 40","I am the RWA president, can you put a stall in our society?","RWA contact","Open",{society:"Sample Heights",flats:320}],
["28 Dec 12:10","WhatsApp","Vikas Jain","9000000012","Sohna Road","Kal subah pickup kar lena","Pickup","Closed"],
["28 Dec 12:25","Walk-in","Raju Prasad","9000000013","Sector 31","Washerman job, 3 years experience","Job applicant","Open",{skill:"Washerman",exp:3,avail:"In 15 days"}],
["28 Dec 12:48","Phone call","Anita Rao","9000000014","DLF Phase 4","My order is late, 5 days ho gaye","Complaint","Closed"],
["28 Dec 13:15","WhatsApp","Imran Khan","9000000015","Sector 45","Press ka kaam aata hai, naukri chahiye","Job applicant","Open",{skill:"Presser",exp:5,avail:"Now"}],
["28 Dec 14:02","WhatsApp","Pooja Sethi","9000000016","Sector 56","Hi","Pickup","Closed"],
["28 Dec 14:20","Franchise portal","Harish Goel","9000000017","Palam Vihar","I have a shop on rent","Franchise lead","Open",{city:"Gurugram",budget:"20 lakh+"}],
["28 Dec 14:45","Phone call","Dinesh Chand","9000000018","Sector 52","Washerman, 10 saal ka experience hai","Job applicant","Open",{skill:"Washerman",exp:10,avail:"Now"}],
["28 Dec 15:10","WhatsApp","CleanChem Traders","9000000019","Manesar","Wholesale detergent and solvent price list bhej raha hoon","Vendor","Open",{product:"Detergent, solvent"}],
["28 Dec 15:36","Walk-in","Sanjay Verma","9000000020","Sector 14","Pickup from home possible?","Pickup","Closed"],
["28 Dec 16:05","WhatsApp","Lakhan Singh","9000000021","Sector 57","Dhobi hoon, job chahiye, 5 saal","Job applicant","Open",{skill:"Washerman",exp:5,avail:"Now"}],
["28 Dec 16:40","Phone call","Meera Joshi","9000000022","Sector 46","Colour fade ho gaya, refund chahiye","Complaint","Open"],
["28 Dec 17:15","Meta ads","Rohit Dua","9000000023","Sikanderpur","Pickup available in Sikanderpur?","Pickup","Closed"],
["28 Dec 18:02","WhatsApp","Bhola Ram","9000000024","Sector 40","Washerman ka kaam, 7 saal","Job applicant","Open",{skill:"Washerman",exp:7,avail:"Now"}],
["29 Dec 09:03","WhatsApp","Aman Bedi","9000000002","Sector 14","I like your service, how can I open a franchise?","Franchise lead","Open",{city:"Gurugram",budget:"Not shared"}],
["29 Dec 09:15","Phone call","Kavita Singh","9000000025","Sector 52","Collect 3 blankets please","Pickup","Closed"],
["29 Dec 09:28","Walk-in","Suresh Pal","9000000026","Sector 46","Need job as washerman, fresher","Job applicant","Open",{skill:"Washerman",exp:0,avail:"Now"}],
["29 Dec 09:50","WhatsApp","Nitin Arora","9000000027","Sohna Road","Rate kya hai?","Pickup","Closed"],
["29 Dec 10:12","Phone call","Gopal Das","9000000028","Jharsa","Washerman, 2 saal experience, naukri chahiye","Job applicant","Open",{skill:"Washerman",exp:2,avail:"In 7 days"}],
["29 Dec 10:30","WhatsApp","Neha Kapoor","+91-9000000005","Sector 56","Daag wali shirt ka kya hua?","Complaint","Open"],
["29 Dec 10:55","WhatsApp","Mrs. Bhatia","9000000029","Sector 57","Our society needs a laundry partner","RWA contact","Open",{society:"Sample Greens",flats:180}],
["29 Dec 11:20","Phone call","Tarun Gill","9000000030","DLF Phase 4","Pickup for curtains","Pickup","Open"],
["29 Dec 11:42","WhatsApp","Kishan Lal","9000000031","Sector 45","Dhobi, 12 saal ka kaam kiya hai","Job applicant","Open",{skill:"Washerman",exp:12,avail:"Now"}],
["29 Dec 12:08","Franchise portal","Simran Kohli","9000000032","Sector 56","Call me after 5 pm","Franchise lead","Open",{city:"Delhi",budget:"15-20 lakh"}],
["29 Dec 12:35","Walk-in","Manoj Yadav","9000000033","Badshahpur","Washerman job, 9 years","Job applicant","Open",{skill:"Washerman",exp:9,avail:"Now"}],
["29 Dec 13:05","Phone call","SteamPro Machines","9000000034","Noida","We sell boilers and steam press machines","Vendor","Open",{product:"Boilers, machines"}],
["29 Dec 14:10","WhatsApp","Alka Gupta","9000000035","Sector 31","Pickup kab hoga?","Pickup","Open"],
["29 Dec 14:32","WhatsApp","Naresh Kumar","9000000036","Wazirabad","Rider job available?","Job applicant","Open",{skill:"Rider",exp:2,avail:"Now"}],
["29 Dec 15:01","Google ads","Farah Ali","9000000037","Sector 45","Need laundry pickup every week","Pickup","Open"],
["29 Dec 15:25","Phone call","Om Prakash","9000000038","Sector 14","Washerman hoon, 6 saal","Job applicant","Open",{skill:"Washerman",exp:6,avail:"Now"}],
["29 Dec 16:10","WhatsApp","Vikas Jain","9000000012","Sohna Road","Button toot gaya, very bad service","Complaint","Open"],
["29 Dec 16:44","Walk-in","Ganga Ram","9000000039","Sector 40","Dhobi ka kaam, 15 saal","Job applicant","Open",{skill:"Washerman",exp:15,avail:"In 30 days"}],
["29 Dec 17:20","Meta ads","Yash Tandon","9000000040","Palam Vihar","Franchise chahiye, budget 12 lakh","Franchise lead","Open",{city:"Gurugram",budget:"10-15 lakh"}],
["29 Dec 18:05","WhatsApp","Secretary, Block C","9000000041","Sector 52","RWA secretary here, please call","RWA contact","Open",{society:"Sample Enclave",flats:240}],
["30 Dec 09:10","WhatsApp","Ravi Shankar","9000000042","Sector 46","Washerman, 5 saal, job chahiye","Job applicant","Open",{skill:"Washerman",exp:5,avail:"Now"}],
["30 Dec 09:25","Phone call","Isha Menon","9000000043","Sector 56","Please collect 1 lehenga","Pickup","Open"],
["30 Dec 09:40","Walk-in","PrintKart","9000000044","Sector 14","Vendor for printed bags and tags","Vendor","Open",{product:"Bags, tags"}],
["30 Dec 10:05","WhatsApp","Farah Ali","90000-00037","Sector 45","Pickup time 6 pm kar do","Pickup","Open"],
["30 Dec 10:20","Phone call","Chandan Jha","9000000045","Sikanderpur","Store helper ki naukri chahiye","Job applicant","Open",{skill:"Helper",exp:1,avail:"Now"}]
];
const EXAMPLE = [
["30 Dec 11:02","WhatsApp","New customer","9000000101","Sector 45","Pickup chahiye, Sector 45","Pickup","Open"],
["30 Dec 11:09","Phone call","Priya Nair","9000000008","Sector 52","Please collect 3 suits","Pickup","Open"],
["30 Dec 11:17","WhatsApp","Tarun Gill","9000000030","DLF Phase 4","Shirt pe daag reh gaya","Complaint","Open"],
["30 Dec 11:28","Meta ads","Sahil Khanna","9000000102","Noida","Want to open a franchise in Noida","Franchise lead","Open",{city:"Noida",budget:"Not shared"}],
["30 Dec 11:40","Walk-in","Birju Lal","9000000103","Sector 46","Washerman hoon, 6 saal ka kaam","Job applicant","Open",{skill:"Washerman",exp:6,avail:"Now"}],
["30 Dec 11:55","Phone call","Metro Supplies","9000000104","Manesar","We supply hangers and covers","Vendor","Open",{product:"Hangers, covers"}]
];
const EMPLOYEES = [
["Asha (support)","9000000201","Central support"],["Vivek (franchise sales)","9000000202","Franchise sales"],
["Jyoti (HR)","9000000203","HR"],["Tariq (procurement)","9000000204","Procurement"]
];
