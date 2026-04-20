"""
Create sample medical dialogue data for testing
This allows you to test the system without downloading from Kaggle
"""

import sys
from pathlib import Path
import pandas as pd

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

def create_sample_data():
    """Generate sample medical Q&A data"""
    
    print("=" * 60)
    print("Creating Sample Medical Dialogue Dataset")
    print("=" * 60)
    print()
    
    # Sample medical Q&A pairs
    qa_pairs = [
        {
            "question": "What are the common symptoms of diabetes?",
            "answer": "Common symptoms of diabetes include increased thirst, frequent urination, extreme hunger, unexplained weight loss, fatigue, blurred vision, slow-healing sores, and frequent infections. Type 1 diabetes symptoms often appear suddenly, while type 2 diabetes symptoms develop more gradually."
        },
        {
            "question": "How can I lower my blood pressure naturally?",
            "answer": "Natural ways to lower blood pressure include: maintaining a healthy weight, exercising regularly (at least 30 minutes most days), eating a balanced diet rich in fruits, vegetables, and whole grains, reducing sodium intake, limiting alcohol consumption, managing stress through relaxation techniques, and getting adequate sleep. However, always consult with your healthcare provider for personalized advice."
        },
        {
            "question": "What causes migraine headaches?",
            "answer": "Migraines can be triggered by various factors including stress, hormonal changes, certain foods and drinks (like aged cheese, alcohol, caffeine), sensory stimuli (bright lights, loud sounds), sleep changes, weather changes, and certain medications. The exact cause involves changes in brain chemistry and blood flow, but triggers vary between individuals."
        },
        {
            "question": "Is fever always a sign of infection?",
            "answer": "While fever is commonly associated with infections, it's not always the case. Fever can result from various causes including viral or bacterial infections, heat exhaustion, certain inflammatory conditions, some medications, immunizations, and certain cancers. A fever is the body's natural response to fighting illness. However, persistent or very high fever should be evaluated by a healthcare professional."
        },
        {
            "question": "What are the early signs of heart disease?",
            "answer": "Early signs of heart disease may include chest pain or discomfort (angina), shortness of breath, pain or numbness in legs or arms, fatigue, dizziness, irregular heartbeat, and swollen feet or ankles. However, some people have no symptoms initially. Regular check-ups, blood pressure monitoring, and cholesterol screening are important for early detection."
        },
        {
            "question": "How much water should I drink daily?",
            "answer": "General recommendations suggest about 8 glasses (64 ounces or 2 liters) of water per day, though individual needs vary based on factors like activity level, climate, health status, and body size. A good indicator of adequate hydration is pale yellow urine. Athletes, pregnant women, and those in hot climates may need more."
        },
        {
            "question": "What's the difference between cold and flu?",
            "answer": "While both are respiratory illnesses, flu symptoms are usually more severe and come on suddenly. Flu typically includes high fever, body aches, extreme fatigue, and dry cough. Cold symptoms are milder and develop gradually, usually including runny nose, sore throat, and congestion. Flu can lead to serious complications, while colds rarely do."
        },
        {
            "question": "Can stress cause physical symptoms?",
            "answer": "Yes, chronic stress can cause numerous physical symptoms including headaches, muscle tension, fatigue, chest pain, upset stomach, sleep problems, changes in appetite, and weakened immune system. Long-term stress is also associated with increased risk of heart disease, high blood pressure, diabetes, and mental health conditions."
        },
        {
            "question": "What are the benefits of regular exercise?",
            "answer": "Regular exercise offers numerous benefits: strengthens cardiovascular system, helps maintain healthy weight, improves mental health and mood, strengthens bones and muscles, reduces risk of chronic diseases, improves sleep quality, boosts energy levels, enhances cognitive function, and increases longevity. Aim for at least 150 minutes of moderate activity per week."
        },
        {
            "question": "When should I see a doctor for back pain?",
            "answer": "See a doctor for back pain if: it persists beyond a few weeks, is severe and doesn't improve with rest, spreads down one or both legs, causes weakness or numbness in legs, is accompanied by unexplained weight loss, occurs after a fall or injury, or is accompanied by fever, bowel/bladder problems, or night sweats."
        }
    ]
    
    # Create formatted dialogue
    data = []
    for qa in qa_pairs:
        text = f"Patient: {qa['question']}\nDoctor: {qa['answer']}"
        data.append({"text": text})
    
    # Create DataFrame
    df = pd.DataFrame(data)
    
    # Save to file
    output_dir = Path("./data")
    output_dir.mkdir(exist_ok=True)
    
    output_file = output_dir / "sample_dialogue.csv"
    df.to_csv(output_file, index=False)
    
    print(f"✓ Created sample dataset with {len(data)} examples")
    print(f"✓ Saved to: {output_file}")
    print()
    print("Dataset format:")
    print(df.head(2))
    print()
    print("=" * 60)
    print("Next Steps:")
    print("=" * 60)
    print()
    print("1. Start the API server:")
    print("   python main.py")
    print()
    print("2. Train the model (optional - for demonstration):")
    print("   curl -X POST http://localhost:8000/train \\")
    print("     -H 'Content-Type: application/json' \\")
    print("     -d '{\"dataset_path\": \"./data/sample_dialogue.csv\", \"epochs\": 1}'")
    print()
    print("3. Or chat directly (model will use pre-trained weights):")
    print("   curl -X POST http://localhost:8000/chat \\")
    print("     -H 'Content-Type: application/json' \\")
    print("     -d '{\"message\": \"What are symptoms of diabetes?\"}'")
    print()
    print("Note: This is sample data for testing. For production use,")
    print("download larger datasets from Kaggle after accepting terms.")
    print()


if __name__ == "__main__":
    create_sample_data()
