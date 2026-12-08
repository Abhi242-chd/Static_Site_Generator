import unittest
from htmlnode import HTMLNode

class TestHTMLNode(unittest.TestCase):
    def testing_property(self):
        node = HTMLNode(tag= 'test node', props={
    "href": "https://www.google.com",
    "target": "_blank",
})      
        self.assertEqual(node.props_to_html(),  ' href="https://www.google.com" target="_blank"')
    def testing_property2(self):
        node = HTMLNode(tag='test node 2', props={
                          'href': "https://www.google.com",
                          'target': "_blank",
                          'rel': "noopener noreferrer",
                          'title': "Visit Google",
                          'className': "my-link",
                          'onClick': '(e) => console.log("clicked")',
                        })
        Expected = ' href="https://www.google.com" target="_blank" rel="noopener noreferrer" title="Visit Google" className="my-link" onClick="(e) => console.log("clicked")"' 
        
        self.assertEqual(node.props_to_html(),  Expected)

    def testing_not_equal_test(self):
        node = HTMLNode('test node not equal', 'jojo', children = [HTMLNode('checking')], props = {
                          'href': "https://www.google.com",
                          'target': "_blank",
                          'rel': "noopener noreferrer",
                          'title': "Visit Google",
                          'className': "my-link",
                          'onClick': '(e) => console.log("clicked")',
                        })
        node2 =  HTMLNode('test node 1', 'jojo', children = [HTMLNode('checking')], props = {
                 'href': "https://www.google.com",
                          'target': "_blank",
                          'rel': "noopener noreferrer",
                          'title': "Visit Google",
                          'className': "my-link",
                                         })
       
        
        self.assertNotEqual(node, node2)


    def test_to_html_props(self):
        node = HTMLNode(
            "div",
            "Hello, world!",
            None,
            {"class": "greeting", "href": "https://boot.dev"},
        )
        self.assertEqual(
            node.props_to_html(),
            ' class="greeting" href="https://boot.dev"',
        )

    def test_values(self):
        node = HTMLNode(
            "div",
            "I wish I could read",
        )
        self.assertEqual(
            node.tag,
            "div",
        )
        self.assertEqual(
            node.value,
            "I wish I could read",
        )
        self.assertEqual(
            node.children,
            None,
        )
        self.assertEqual(
            node.props,
            None,
        )

    def test_repr(self):
        node = HTMLNode(
            "p",
            "What a strange world",
            None,
            {"class": "primary"},
        )
        self.assertEqual(
            node.__repr__(),
            "HTMLNode(tag: p, value: What a strange world, children: None, props: {'class': 'primary'})",
        )


if __name__ == "__main__":
    unittest.main()


                
           
if __name__ == "__main__":
    unittest.main()
