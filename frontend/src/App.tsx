import { useEffect, useState } from "react";

interface Config {
  id: number;
  name: string;
  type: string;
}

function App() {
  const [configs, setConfigs] = useState<Config[]>([])
  const [loading, setLoading] = useState(true)
  
  useEffect(() => {
    fetch("http:127.0.0.1:8080/api/configs")
    .then((res) => res.json())
    .then((data) => {
      setConfigs(data.data)
      setLoading(false)
    })
    .catch((err) => {
      console.log('请求失败', err)
      setLoading(false)
    })
  }, [])
}
