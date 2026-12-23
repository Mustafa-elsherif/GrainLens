import sys
import unittest
from mcp import ClientSession,StdioServerParameters
from mcp.client.stdio import stdio_client
from grain import ROOT
from grain.neighbors import neighbors


class Local(unittest.IsolatedAsyncioTestCase):
    async def test_session(self):
        params=StdioServerParameters(command=sys.executable,args=[str(ROOT/'server.py')])
        async with stdio_client(params) as streams,ClientSession(*streams) as client:
            await client.initialize()
            tools=(await client.list_tools()).tools
            self.assertEqual(len(tools),3)
            for tool in tools:
                self.assertTrue(tool.annotations.readOnlyHint)
                result=await client.call_tool(tool.name,dict(sample_id=6604))
                self.assertFalse(result.isError)
            self.assertTrue((await client.call_tool('similar_shapes',dict(sample_id=6604,limit=11))).isError)

    def test_neighbors_exclude_query(self):
        result=neighbors(6604)
        self.assertEqual(len(result),4)
        self.assertTrue(all(r['id']!=6604 for r in result))
        self.assertEqual(result,sorted(result,key=lambda r:r['distance']))
