from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations
from grain.lab import inspect_sample,sweep
from grain.neighbors import neighbors

app=FastMCP('GrainLens')
read=ToolAnnotations(readOnlyHint=True,destructiveHint=False,idempotentHint=True,openWorldHint=False)


@app.tool(annotations=read)
def inspect_bean(sample_id:int,scale:float=1)->dict:
    """Compare both networks on a public sample such as 6604."""
    return inspect_sample(sample_id,scale)


@app.tool(annotations=read)
def scale_sweep(sample_id:int)->list[dict]:
    """Return first choices for seven magnifications from 70 to 130 percent."""
    return sweep(sample_id)


@app.tool(annotations=read)
def similar_shapes(sample_id:int,limit:int=4)->list[dict]:
    """Find other public samples with similar proportions."""
    return neighbors(sample_id,limit)


if __name__=='__main__':
    app.run(transport='stdio')
