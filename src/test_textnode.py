import unittest
from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)
        node.text_type = TextType.ITALIC
        node2.text_type = TextType.ITALIC
        self.assertEqual(node, node2)
        node.text_type = TextType.CODE_TEXT
        node2.text_type = TextType.CODE_TEXT
        self.assertEqual(node, node2)
        node.url = "https://localhost2080"
        node.text_type = TextType.LINKS
        node2.url = "https://localhost2080"
        node2.text_type = TextType.LINKS
        self.assertEqual(node, node2)
        node.text_type = TextType.IMAGE
        node2.text_type = TextType.IMAGE
        self.assertEqual(node, node2)
    
    def test_not_eq(self):
        node = TextNode("This is 1st text node", TextType.ITALIC)
        node2 = TextNode("This is 1st text node", TextType.BOLD)
        self.assertNotEqual(node, node2)
        node2.text = "This is 2nd text node"
        node2.text_type = TextType.ITALIC
        self.assertNotEqual(node, node2)
        node.text = "This is 2nd text node"
        node.text_type = TextType.LINKS
        node.url = "https://google.com"
        self.assertNotEqual(node, node2)
        node2.url = "https://google.com"
        node2.text_type = TextType.LINKS
        node.url = None
        node.text_type = TextType.CODE_TEXT
        self.assertNotEqual(node, node2)
        node.url = "https://google.com"
        node.text_type = TextType.IMAGE
        self.assertNotEqual(node, node2)
        node2.url = None
        self.assertNotEqual(node, node2)


if __name__ == "__main__":
    unittest.main()
