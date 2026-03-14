from pymongo import MongoClient

# connect to MongoDB
client = MongoClient("mongodb://localhost:27017")

db = client["adaptive_testing"]
questions_collection = db["questions"]

questions = [

{
"question": "Solve for x: 2x + 3 = 7",
"options": ["1","2","3","4"],
"correct_answer": "2",
"difficulty": 0.2,
"topic": "Algebra",
"tags": ["linear equation"]
},

{
"question": "What is 5 + 7?",
"options": ["10","11","12","13"],
"correct_answer": "12",
"difficulty": 0.1,
"topic": "Arithmetic",
"tags": ["addition"]
},

{
"question": "Area of square with side 4?",
"options": ["12","16","20","24"],
"correct_answer": "16",
"difficulty": 0.3,
"topic": "Geometry",
"tags": ["area"]
},

{
"question": "If x² = 25, x can be?",
"options": ["5","-5","both","none"],
"correct_answer": "both",
"difficulty": 0.4,
"topic": "Algebra",
"tags": ["quadratic"]
},

{
"question": "Probability of head in fair coin?",
"options": ["0.25","0.5","0.75","1"],
"correct_answer": "0.5",
"difficulty": 0.3,
"topic": "Probability",
"tags": ["coin"]
},

{
"question": "Synonym of 'abundant'?",
"options": ["scarce","plentiful","rare","tiny"],
"correct_answer": "plentiful",
"difficulty": 0.5,
"topic": "Vocabulary",
"tags": ["synonym"]
},

{
"question": "10% of 200?",
"options": ["10","20","30","40"],
"correct_answer": "20",
"difficulty": 0.2,
"topic": "Arithmetic",
"tags": ["percentage"]
},

{
"question": "Square root of 144?",
"options": ["10","11","12","13"],
"correct_answer": "12",
"difficulty": 0.3,
"topic": "Arithmetic",
"tags": ["roots"]
},

{
"question": "Perimeter of square with side 5?",
"options": ["10","15","20","25"],
"correct_answer": "20",
"difficulty": 0.3,
"topic": "Geometry",
"tags": ["perimeter"]
},

{
"question": "Antonym of 'rapid'?",
"options": ["slow","fast","quick","speedy"],
"correct_answer": "slow",
"difficulty": 0.5,
"topic": "Vocabulary",
"tags": ["antonym"]
},

{
"question": "7 × 8 = ?",
"options": ["54","56","58","60"],
"correct_answer": "56",
"difficulty": 0.2,
"topic": "Arithmetic",
"tags": ["multiplication"]
},

{
"question": "Angle sum of triangle?",
"options": ["90","180","270","360"],
"correct_answer": "180",
"difficulty": 0.3,
"topic": "Geometry",
"tags": ["triangle"]
},

{
"question": "Solve: 3x = 12",
"options": ["2","3","4","5"],
"correct_answer": "4",
"difficulty": 0.2,
"topic": "Algebra",
"tags": ["linear"]
},

{
"question": "Cube of 3?",
"options": ["6","9","27","81"],
"correct_answer": "27",
"difficulty": 0.3,
"topic": "Arithmetic",
"tags": ["power"]
},

{
"question": "If probability of event is 1 it means?",
"options": ["impossible","certain","unlikely","random"],
"correct_answer": "certain",
"difficulty": 0.4,
"topic": "Probability",
"tags": ["concept"]
},

{
"question": "Mean of 2,4,6?",
"options": ["3","4","5","6"],
"correct_answer": "4",
"difficulty": 0.4,
"topic": "Statistics",
"tags": ["mean"]
},

{
"question": "2² + 3² = ?",
"options": ["10","12","13","15"],
"correct_answer": "13",
"difficulty": 0.5,
"topic": "Algebra",
"tags": ["powers"]
},

{
"question": "Area of circle formula?",
"options": ["πr²","2πr","πd","r²"],
"correct_answer": "πr²",
"difficulty": 0.5,
"topic": "Geometry",
"tags": ["circle"]
},

{
"question": "Opposite of 'expand'?",
"options": ["grow","stretch","contract","increase"],
"correct_answer": "contract",
"difficulty": 0.6,
"topic": "Vocabulary",
"tags": ["antonym"]
},

{
"question": "15% of 300?",
"options": ["30","45","50","60"],
"correct_answer": "45",
"difficulty": 0.4,
"topic": "Arithmetic",
"tags": ["percentage"]
}

]

questions_collection.insert_many(questions)

print("20 questions inserted successfully!")