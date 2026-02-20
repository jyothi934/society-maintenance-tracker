const express = require("express");
const cors = require("cors");
const { createClient } = require("@supabase/supabase-js");

const app = express();
app.use(cors());
app.use(express.json());

// 🔥 REPLACE WITH YOUR REAL VALUES
const supabaseUrl ="https://purzyqammdfqvrplsldh.supabase.co";
const supabaseKey ="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InB1cnp5cWFtbWRmcXZycGxzbGRoIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzEzMDYzOTQsImV4cCI6MjA4Njg4MjM5NH0.QbOc_8V5QQa3-Hv6_ALmOImJ1AtgYxebfDMK7AZjfhq";
JWT_SECRET="mysupersecretkey123456";

const supabase = createClient(supabaseUrl, supabaseKey);

// ================= GET ALL RESIDENTS =================
app.get("/api/residents", async (req, res) => {
  const { data, error } = await supabase
    .from("residents")
    .select("*");

  if (error) return res.status(500).json({ error: error.message });

  res.json(data);
});

// ================= ADD RESIDENT =================
app.post("/api/residents", async (req, res) => {
  const { name, email, flat } = req.body;

  const { data, error } = await supabase
    .from("residents")
    .insert([{ name, email, flat }]);

  if (error) return res.status(500).json({ error: error.message });

  res.json(data);
});

// ================= DELETE RESIDENT =================
app.delete("/api/residents/:id", async (req, res) => {
  const { id } = req.params;

  const { error } = await supabase
    .from("residents")
    .delete()
    .eq("id", id);

  if (error) return res.status(500).json({ error: error.message });

  res.json({ message: "Deleted" });
});

app.listen(5000, () => {
  console.log("Server running on http://localhost:5000");
});