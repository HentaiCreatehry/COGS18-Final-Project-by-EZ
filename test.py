import modules as mod

def test_better_input():
    """Test the better_input function with various inputs"""
    
    # Test 1: A regular one
    assert mod.better_input("hello") == "hello"
    
    # Test 2: Uppercase letters should become lowercase
    assert mod.better_input("HELLO") == "hello"
    
    # Test 3: Mixed case
    assert mod.better_input("HeLLo") == "hello"
    
    # Test 4: Remove numbers
    assert mod.better_input("hello123") == "hello"
    
    # Test 5: Remove special characters
    assert mod.better_input("hello!@#$") == "hello"
    
    # Test 6: Remove spaces
    assert mod.better_input("hello world") == "helloworld"

    

def test_reverse_next():
    """Test the reverse_next function with various inputs"""
    
    # Test 1: A regular one
    assert mod.reverse_next("app") == "qqb"
    
    # Test 2: Test with uppercase (should be cleaned before processing)
    assert mod.reverse_next("App") == "qqb"
    
    # Test 3: Test with numbers and special chars
    assert mod.reverse_next("ab!123c") == "dcb"
    
    # Test 4: Edge case with 'z'
    assert mod.reverse_next("xyz") == "azy"
    
    # Test 5: Multiple 'z's
    assert mod.reverse_next("zzz") == "aaa"

    

def test_reverse_pre():
    """Test the reverse_pre function with various inputs"""

    # Test 1: A regular one
    assert mod.reverse_pre("bee") == "dda"
    
    # Test 2: Test with uppercase(should be cleaned first)
    assert mod.reverse_pre("Bee") == "dda"
    
    # Test 3: Edge case with 'a'
    assert mod.reverse_pre("abc") == "baz"
    
    # Test 4: Multiple 'a's
    assert mod.reverse_pre("aaa") == "zzz"


def test_encrypter_select():
    """Test the encrypter_select function"""
    
    test_phrase = "hello"
    
    # Test 1: Select 'next' function
    result_next = mod.encrypter_select(test_phrase, "next")
    expected_next = mod.reverse_next(test_phrase)
    assert result_next == expected_next
    
    # Test 2: Select 'previous' function
    result_prev = mod.encrypter_select(test_phrase, "previous")
    expected_prev = mod.reverse_pre(test_phrase)
    assert result_prev == expected_prev
    
    # Test 3: Invalid selector
    result_invalid = mod.encrypter_select(test_phrase, "invalid")
    assert result_invalid == " Choose between 'next' or 'previous'."
    
    # Test 4: Test with special characters
    assert mod.encrypter_select("Test!123", "next") == mod.reverse_next("Test!123")
    
    # Test 5: Test empty string
    assert mod.encrypter_select("", "next") == ""
    assert mod.encrypter_select("", "previous") == ""