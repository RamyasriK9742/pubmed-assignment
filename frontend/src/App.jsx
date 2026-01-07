
import {BrowserRouter,Routes,Route} from "react-router-dom";
import SearchPage from "./components/SearchPage";
import DetailPage from "./components/DetailPage";
export default ()=> (
<BrowserRouter>
 <Routes>
  <Route path="/" element={<SearchPage/>}/>
  <Route path="/publication/:pmid" element={<DetailPage/>}/>
 </Routes>
</BrowserRouter>
);
