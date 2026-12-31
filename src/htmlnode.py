class HTMLNode():
    def __init__(self,tag=None,value=None,children=None,props=None):
        self.tag=tag
        self.value=value
        self.children=children
        self.props=props

    def to_html(self):
        raise NotImplementedError("to_html method not implemented")


    def props_to_html(self):
        if not self.props:
            return""
        string=""
        for key,value in self.props.items():
            string+=f' {key}="{value}"'
        return string

    def __repr__(self):
        return f"tag: {self.tag}\nvalue: {self.value}\nchildren: {self.children}\nprops: {self.props}"

class LeafNode(HTMLNode):
    def __init__ (self,tag,value,props=None):
        super().__init__(tag,value,None,props)

    def to_html(self):
        if self.value==None :
            raise ValueError ("all leaf noted must have value ")
        if self.tag==None:
            return self.value
        return f'<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>'

        def __repr__(self):
            return f"tag: {self.tag}\nvalue: {self.value}\nprops: {self.props}"
