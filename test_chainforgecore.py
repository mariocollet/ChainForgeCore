# test_chainforgecore.py
"""
Tests for ChainForgeCore module.
"""

import unittest
from chainforgecore import ChainForgeCore

class TestChainForgeCore(unittest.TestCase):
    """Test cases for ChainForgeCore class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ChainForgeCore()
        self.assertIsInstance(instance, ChainForgeCore)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ChainForgeCore()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
