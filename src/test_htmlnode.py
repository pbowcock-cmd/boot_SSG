from htmlnode import HTMLNode,LeafNode
import unittest

class TestHTMLNode(unittest.TestCase):
    def test_props_to_html_none(self):
        node=HTMLNode()
        self.assertEqual(node.props_to_html(),"")

    def test_props_to_html_single(self):
        node=HTMLNode(props={"href": "https://www.google.com"})
        self.assertEqual(node.props_to_html(),' href="https://www.google.com"')

    def test_props_to_html_multi(self):
        node=HTMLNode(props={"href": "https://www.google.com","target": "facebook.com"})
        self.assertEqual(node.props_to_html(),' href="https://www.google.com" target="facebook.com"')

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")


    def test_leaf_to_html_no_value(self):
        node = LeafNode("p", None)
        with self.assertRaises(ValueError):
            node.to_html()
    def test_leaf_html_none(self):
        node=LeafNode(None, "Just plain text")
        self.assertEqual(node.to_html(), "Just plain text")








if __name__ == "__main__":
    unittest.main()
