
import {useParams} from "react-router-dom";
import {useEffect,useState} from "react";
const API="/api/v1";
export default function(){
 const{pmid}=useParams();const[p,setP]=useState(null);
 useEffect(()=>{fetch(`${API}/details?ids=${pmid}`).then(r=>r.json()).then(d=>setP(d[0]));},[pmid]);
 if(!p) return <p>Loading...</p>;
 return(<div>
  <h2>{p.title}</h2>
  <p>{p.abstract}</p>
  <p><b>Authors:</b>{p.authors.join(", ")}</p>
  <p><b>MeSH:</b>{p.mesh_terms.join(", ")}</p>
  <a href={p.external_link}>View on PubMed</a>
 </div>);
}
