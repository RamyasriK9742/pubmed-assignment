
import {useState,useEffect} from "react";
import {Link} from "react-router-dom";
const API="/api/v1";
export default function(){
 const[q,setQ]=useState("");const[r,setR]=useState([]);const[p,setP]=useState(1);
 useEffect(()=>{if(q) s();},[p]);
 async function s(){
  const a=await fetch(`${API}/search?query=${q}&page=${p}`,{method:"POST"});
  const d=await a.json();
  if(d.idlist){
   const dr=await fetch(`${API}/details?ids=${d.idlist.join(",")}`);
   setR(await dr.json());
  }
 }
 return(<div>
  <h1>PubMed Explorer</h1>
  <input value={q} onChange={e=>setQ(e.target.value)}/>
  <button onClick={()=>{setP(1);s();}}>Search</button>
  {r.map(x=>(<div key={x.pmid}>
   <Link to={`/publication/${x.pmid}`}>{x.title}</Link> ({x.year})
  </div>))}
  <button disabled={p===1} onClick={()=>setP(p-1)}>Prev</button>
  <button onClick={()=>setP(p+1)}>Next</button>
 </div>);
}
