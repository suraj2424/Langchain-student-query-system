"""
Simple test script to verify the system works without OpenAI API
Tests data access and role-based filtering
"""
from src.data_access import DataAccess
import pandas as pd


def test_data_loading():
    """Test that data loads correctly"""
    print("Testing data loading...")
    data_access = DataAccess()
    
    assert len(data_access.students_df) == 10, "Should have 10 students"
    assert len(data_access.admins_df) == 4, "Should have 4 admins"
    print("✓ Data loaded successfully")
    return data_access


def test_admin_context():
    """Test admin context retrieval"""
    print("\nTesting admin context...")
    data_access = DataAccess()
    
    admin = data_access.get_admin_context("A001")
    assert admin['admin_name'] == "Mr. Rajesh Kumar"
    assert admin['grade'] == 8
    assert admin['region'] == "North"
    print("✓ Admin context retrieved correctly")


def test_role_based_filtering():
    """Test role-based access control"""
    print("\nTesting role-based filtering...")
    data_access = DataAccess()
    
    # Test Grade Admin (A001)
    accessible = data_access.get_accessible_data("A001")
    assert len(accessible) == 6, f"Grade admin should see 6 students, got {len(accessible)}"
    assert all(accessible['grade'] == 8), "Should only see Grade 8 students"
    assert all(accessible['region'] == "North"), "Should only see North region"
    print("✓ Grade Admin filtering works")
    
    # Test Class Admin (A002)
    accessible = data_access.get_accessible_data("A002")
    assert len(accessible) == 3, f"Class admin should see 3 students, got {len(accessible)}"
    assert all(accessible['grade'] == 8), "Should only see Grade 8"
    assert all(accessible['class'] == "A"), "Should only see Class A"
    print("✓ Class Admin filtering works")
    
    # Test Region Admin (A003)
    accessible = data_access.get_accessible_data("A003")
    assert len(accessible) == 6, f"Region admin should see 6 students, got {len(accessible)}"
    assert all(accessible['region'] == "North"), "Should only see North region"
    print("✓ Region Admin filtering works")


def test_data_queries():
    """Test basic data queries without AI"""
    print("\nTesting basic data queries...")
    data_access = DataAccess()
    
    # Get data for Grade Admin
    accessible = data_access.get_accessible_data("A001")
    
    # Query: Students who haven't submitted homework
    pending = accessible[accessible['homework_submitted'] == False]
    print(f"  Students with pending homework: {len(pending)}")
    assert len(pending) == 3, "Should have 3 students with pending homework"
    
    # Query: Students with high scores
    high_scorers = accessible[accessible['quiz_score'] > 85]
    print(f"  Students scoring above 85: {len(high_scorers)}")
    assert len(high_scorers) == 3, "Should have 3 high scorers"
    
    # Query: Average score
    avg_score = accessible['quiz_score'].mean()
    print(f"  Average quiz score: {avg_score:.2f}")
    assert 80 < avg_score < 90, "Average should be between 80 and 90"
    
    print("✓ Basic queries work correctly")


def display_summary():
    """Display a summary of the data"""
    print("\n" + "="*60)
    print("DATA SUMMARY")
    print("="*60)
    
    data_access = DataAccess()
    
    print("\nAdmins and their access:")
    for _, admin in data_access.admins_df.iterrows():
        accessible = data_access.get_accessible_data(admin['admin_id'])
        print(f"\n{admin['admin_name']} ({admin['role']})")
        print(f"  Scope: Grade {admin['grade'] or 'All'}, Class {admin['class'] or 'All'}, Region {admin['region']}")
        print(f"  Can access: {len(accessible)} students")
        print(f"  Students: {', '.join(accessible['student_name'].tolist())}")
    
    print("\n" + "="*60)
    print("All tests passed! ✓")
    print("="*60)
    print("\nNext steps:")
    print("1. Set your OPENAI_API_KEY environment variable")
    print("2. Run: streamlit run app.py")
    print("3. Try asking natural language questions!")


if __name__ == "__main__":
    try:
        data_access = test_data_loading()
        test_admin_context()
        test_role_based_filtering()
        test_data_queries()
        display_summary()
    except AssertionError as e:
        print(f"\n✗ Test failed: {e}")
    except Exception as e:
        print(f"\n✗ Error: {e}")
