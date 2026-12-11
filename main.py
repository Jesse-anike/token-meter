from __future__ import annotations
import argparse,json,math
from pathlib import Path
def estimate_tokens(text: str) -> int: return math.ceil(len(text)/4) if text else 0
def estimate_cost(input_text: str,output_text: str,input_rate: float,output_rate: float,requests=1) -> dict:
 it=estimate_tokens(input_text); ot=estimate_tokens(output_text); ic=it/1000*input_rate; oc=ot/1000*output_rate
 return {"estimated_input_tokens":it,"estimated_output_tokens":ot,"estimated_cost_usd_per_request":round(ic+oc,8),"requests":requests,"estimated_total_usd":round((ic+oc)*requests,6),"method":"rough 4-characters-per-token estimate; not provider billing"}
def main():
 p=argparse.ArgumentParser(); s=p.add_subparsers(dest="cmd",required=True); e=s.add_parser("estimate"); e.add_argument("file"); e.add_argument("--input-rate",type=float,required=True); e.add_argument("--output-rate",type=float,required=True); e.add_argument("--requests",type=int,default=1); a=p.parse_args(); d=json.loads(Path(a.file).read_text()); print(json.dumps(estimate_cost(d["input"],d["output"],a.input_rate,a.output_rate,a.requests),indent=2))
if __name__=="__main__":main()
