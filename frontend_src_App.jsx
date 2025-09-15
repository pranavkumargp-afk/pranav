import React, { useState } from "react";
import VoiceInput from "./components/VoiceInput";
import EmotionMeter from "./components/EmotionMeter";
import TrendTracker from "./components/TrendTracker";
import TriggerWordDetector from "./components/TriggerWordDetector";
import SarcasmDetector from "./components/SarcasmDetector";
import ContextAnalyzer from "./components/ContextAnalyzer";

function App() {
  const [input, setInput] = useState("");
  const [analysis, setAnalysis] = useState(null);

  const handleInput = async (text) => {
    setInput(text);
    // Call backend for analysis
    const response = await fetch("/api/analyze", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text }),
    });
    const result = await response.json();
    setAnalysis(result);
  };

  return (
    <div>
      <h1>Mental Illness Text Analyzer</h1>
      <VoiceInput onInput={handleInput} />
      <TriggerWordDetector input={input} />
      <SarcasmDetector analysis={analysis?.sarcasm} />
      <EmotionMeter emotions={analysis?.emotions} />
      <TrendTracker />
      <ContextAnalyzer context={analysis?.context} />
    </div>
  );
}

export default App;