# test_chainblockexplorer.py
"""
Tests for ChainBlockExplorer module.
"""

import unittest
from chainblockexplorer import ChainBlockExplorer

class TestChainBlockExplorer(unittest.TestCase):
    """Test cases for ChainBlockExplorer class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ChainBlockExplorer()
        self.assertIsInstance(instance, ChainBlockExplorer)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ChainBlockExplorer()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
