import os

TEXT = """// One pass + Set. Header separate (data row equal to it kept once); blank
// rows dedupe normally; CRLF normalized; one trailing blank line ignored.
import{readdirSync,readFileSync,writeFileSync,mkdirSync}from'node:fs';
const f=readdirSync('/input').find(x=>x.endsWith('.in'));
let s=readFileSync('/input/'+f,'utf8');
if(s.includes('\\r'))s=s.replaceAll('\\r\\n','\\n');
const lines=s?s.split('\\n'):[];
if(lines.at(-1)==='')lines.pop();
if(lines.length>1&&lines.at(-1)==='')lines.pop();
const seen=new Set(),out=lines.length?[lines[0]]:[];
for(let i=1;i<lines.length;i++){const r=lines[i];if(!seen.has(r)){seen.add(r);out.push(r)}}
mkdirSync('/output',{recursive:true});
writeFileSync('/output/'+f.slice(0,-3)+'.out',out.length?out.join('\\n')+'\\n':'');
"""


def main() -> None:
    assert 1 <= len(TEXT) <= 1000
    assert TEXT.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
