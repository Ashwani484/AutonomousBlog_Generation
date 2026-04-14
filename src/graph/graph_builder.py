from langgraph.graph import StateGraph, START, END
from src.llm.llm import init_llm
from src.states.blogstates import BlogState
from src.nodes.blog_node import BlogNode

#llm=init_llm("grok")

class GraphBuilder:
    def __init__(self,llm):
        self.llm=llm
        self.graph=StateGraph(BlogState)

    def build_topic_graph(self):
        """
        Build a graph to generate blogss based on topic
        """
        self.blog_node_obj=BlogNode(self.llm)

        ## Nodes
        self.graph.add_node("title_creation", self.blog_node_obj.title_creation)
        self.graph.add_node("content_generation",self.blog_node_obj.content_generation)

        ## Edges
        self.graph.add_edge(START,"title_creation")
        self.graph.add_edge("title_creation","content_generation")
        self.graph.add_edge("content_generation",END)

        return self.graph
    
    def build_language_graph(self):
        """
        Build a graph for blog generation with inputs topic and language
        """
        self.blog_node_obj=BlogNode(self.llm)
        print(self.llm)
        ## Nodes
        self.graph.add_node("title_creation", self.blog_node_obj.title_creation)
        self.graph.add_node("content_generation",self.blog_node_obj.content_generation)
        self.graph.add_node("hindi_translation",lambda state: self.blog_node_obj.translation({**state, "current_language": "hindi"}))
        self.graph.add_node("english_translation",lambda state: self.blog_node_obj.translation({**state, "current_language": "english"}))
        self.graph.add_node("route",self.blog_node_obj.route)

        ## edges and conditional edges
        self.graph.add_edge(START, "title_creation")
        self.graph.add_edge("title_creation", "content_generation")
        self.graph.add_edge("content_generation", "route")

        ## conditional edge
        self.graph.add_conditional_edges("route",self.blog_node_obj.route_decision,
                                         {"hindi":"hindi_translation",
                                          "english":"english_translation"})
        
        self.graph.add_edge("hindi_translation",END)
        self.graph.add_edge("english_translation",END)
        return self.graph

    def setup_graph(self, usecase):
        if usecase=="language":
            self.build_language_graph()
        
        if usecase=="topic":
            self.build_topic_graph()

        return self.graph.compile()


