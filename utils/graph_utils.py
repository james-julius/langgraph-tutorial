def display_graph_diagram(graph, export_png=False):
    """Display the graph diagram and optionally export as PNG.

    Args:
        graph: The compiled LangGraph graph
        export_png (bool): If True, saves PNG file and opens it automatically
    """
    try:
        # Always print the Mermaid diagram as text
        print("Mermaid diagram text:")
        print(graph.get_graph().draw_mermaid())

        if export_png:
            # Save the graph as a PNG file
            png_data = graph.get_graph().draw_mermaid_png()
            with open("graph_diagram.png", "wb") as f:
                f.write(png_data)
            print("\nGraph diagram saved as 'graph_diagram.png'")

            # Try to open it automatically (works on macOS, Linux, Windows)
            import subprocess
            import sys
            if sys.platform == "darwin":  # macOS
                subprocess.run(["open", "graph_diagram.png"])
            elif sys.platform == "linux":  # Linux
                subprocess.run(["xdg-open", "graph_diagram.png"])
            elif sys.platform == "win32":  # Windows
                subprocess.run(["start", "graph_diagram.png"], shell=True)
    except Exception as e:
        print(f"Error creating/displaying graph: {e}")
