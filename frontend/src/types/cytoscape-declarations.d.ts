declare module 'cytoscape' {
  interface LayoutOptions {
    animate?: boolean;
  }
  
  interface NodeSingular {
    /* node properties */
  }
  
  interface EdgeSingular {
    /* edge properties */
  }
  
  type Nodes = NodeSingular[];
  type Edges = EdgeSingular[];
  
  interface Core {
    use(plugin: any): void;
    on(event: string, selector: string, handler: () => void): void;
    off(event: string, handler: () => void): void;
    // Add other core methods as needed
  }
  
  function cytoscape(options: cytoscape.Options): Core;
  export = cytoscape;
}

declare module 'cytoscape-cose-bilkent' {
  export = require('cytoscape-cose-bilkent');
}
