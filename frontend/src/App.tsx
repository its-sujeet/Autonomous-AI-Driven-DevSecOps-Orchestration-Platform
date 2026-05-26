import React, { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, Link, useNavigate, Navigate } from 'react-router-dom';
import { LayoutDashboard, Shield, Activity, List, Bell, Settings, Search, Plus, Loader2, AlertCircle, CheckCircle2, Trash2, ExternalLink, Globe, HardDrive, Lock, User as UserIcon, Terminal } from 'lucide-react';
import { scanService, authService } from './services/api';

// --- Auth Components ---

const LoginPage = ({ onLogin }: { onLogin: () => void }) => {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError('');
    try {
      const formData = new FormData();
      formData.append('username', email);
      formData.append('password', password);
      const res = await authService.login(formData);
      localStorage.setItem('sentinel_token', res.data.access_token);
      onLogin();
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Login failed. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-[#020617] flex items-center justify-center p-4 relative overflow-hidden">
      {/* Decorative Blur Backgrounds */}
      <div className="absolute top-0 -left-48 w-96 h-96 bg-blue-600/10 rounded-full blur-[100px] pointer-events-none" />
      <div className="absolute bottom-0 -right-48 w-96 h-96 bg-blue-900/10 rounded-full blur-[100px] pointer-events-none" />
      
      <div className="w-full max-w-md bg-[#0f172a]/80 backdrop-blur-xl border border-slate-800 p-10 rounded-3xl shadow-2xl relative z-10 animate-in fade-in zoom-in-95 duration-500">
        <div className="flex justify-center mb-8">
          <div className="p-4 bg-blue-600 rounded-2xl shadow-xl shadow-blue-600/20">
            <Shield className="w-10 h-10 text-white" />
          </div>
        </div>
        
        <h2 className="text-3xl font-bold text-center mb-2 tracking-tight">Sentinel</h2>
        <p className="text-slate-500 text-center mb-8">Enterprise DevSecOps Orchestrator</p>
        
        {error && (
          <div className="bg-red-500/10 border border-red-500/20 text-red-400 p-4 rounded-xl text-sm mb-6 flex items-center gap-3">
            <AlertCircle size={18} />
            {error}
          </div>
        )}
        
        <form onSubmit={handleSubmit} className="space-y-6">
          <div className="space-y-2">
            <label className="text-xs font-bold text-slate-500 uppercase tracking-widest ml-1">Email Address</label>
            <div className="relative">
              <UserIcon className="absolute left-4 top-1/2 -translate-y-1/2 text-slate-500 w-4 h-4" />
              <input 
                type="email" 
                required 
                value={email} 
                onChange={e => setEmail(e.target.value)}
                className="w-full bg-slate-900/50 border border-slate-700 rounded-2xl py-3.5 pl-11 pr-4 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500/50 transition-all"
                placeholder="admin@sentinel.io"
              />
            </div>
          </div>
          
          <div className="space-y-2">
            <label className="text-xs font-bold text-slate-500 uppercase tracking-widest ml-1">Secret Key</label>
            <div className="relative">
              <Lock className="absolute left-4 top-1/2 -translate-y-1/2 text-slate-500 w-4 h-4" />
              <input 
                type="password" 
                required 
                value={password} 
                onChange={e => setPassword(e.target.value)}
                className="w-full bg-slate-900/50 border border-slate-700 rounded-2xl py-3.5 pl-11 pr-4 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500/50 transition-all"
                placeholder="••••••••"
              />
            </div>
          </div>
          
          <button 
            type="submit" 
            disabled={loading}
            className="w-full bg-blue-600 hover:bg-blue-500 text-white font-bold py-4 rounded-2xl shadow-xl shadow-blue-500/20 transition-all disabled:opacity-50 flex items-center justify-center gap-2"
          >
            {loading ? <Loader2 className="animate-spin" size={20} /> : "Authenticate"}
          </button>
        </form>
        
        <div className="mt-8 text-center text-slate-600 text-xs">
          FOR AUTHORIZED PERSONNEL ONLY
        </div>
      </div>
    </div>
  );
};

// --- Sidebar & Layout ---

const Sidebar = ({ onLogout }: { onLogout: () => void }) => (
  <aside className="w-64 border-r border-slate-800 bg-[#0f172a] p-6 flex flex-col">
    <div className="flex items-center gap-3 mb-10 px-2">
      <div className="p-2 bg-blue-600 rounded-lg">
        <Shield className="w-6 h-6 text-white" />
      </div>
      <h1 className="text-xl font-bold tracking-tight">Sentinel</h1>
    </div>

    <nav className="flex-1 space-y-2">
      <Link to="/" className="flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm font-medium text-slate-400 hover:bg-slate-800 hover:text-slate-200 transition-all">
        <LayoutDashboard size={20} />
        Dashboard
      </Link>
      <Link to="/scans" className="flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm font-medium text-slate-400 hover:bg-slate-800 hover:text-slate-200 transition-all">
        <Activity size={20} />
        Scans
      </Link>
      <Link to="/findings" className="flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm font-medium text-slate-400 hover:bg-slate-800 hover:text-slate-200 transition-all">
        <List size={20} />
        Findings
      </Link>
    </nav>

    <div className="pt-6 border-t border-slate-800 space-y-2">
       <button 
         onClick={async () => { if(window.confirm("Purge ALL data?")) { await scanService.deleteAllScans(); window.location.reload(); }}}
         className="flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm font-medium text-red-400/60 hover:bg-red-500/10 hover:text-red-400 transition-all w-full"
       >
        <Trash2 size={20} />
        Purge Database
      </button>
      <button 
        onClick={onLogout}
        className="flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm font-medium text-slate-500 hover:bg-slate-800 hover:text-slate-300 transition-all w-full"
      >
        <Lock size={20} />
        Logout
      </button>
    </div>
  </aside>
);

const Header = ({ onNewScan }: { onNewScan: () => void }) => (
  <header className="h-16 border-b border-slate-800 bg-[#0f172a]/50 backdrop-blur-md flex items-center justify-between px-8">
    <div className="relative w-96">
      <Search className="absolute left-3 top-1/2 -translate-y-1/2 text-slate-500 w-4 h-4" />
      <input 
        type="text" 
        placeholder="Search targets..." 
        className="w-full bg-slate-900/50 border border-slate-700 rounded-full py-2 pl-10 pr-4 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500/50"
      />
    </div>
    <button 
      onClick={onNewScan}
      className="flex items-center gap-2 bg-blue-600 hover:bg-blue-500 text-white px-4 py-2 rounded-lg text-sm font-medium transition-colors shadow-lg shadow-blue-500/20"
    >
      <Plus size={18} />
      New Scan
    </button>
  </header>
);

// --- Pages ---

const Dashboard = () => {
  const [scans, setScans] = useState<any[]>([]);
  const [stats, setStats] = useState({ total_scans: 0, critical_issues: 0, active_jobs: 0, uptime: '99.9%' });
  const [loading, setLoading] = useState(true);

  const fetchData = async () => {
    try {
      const [scansRes, statsRes] = await Promise.all([
        scanService.listScans(),
        scanService.getStats()
      ]);
      setScans(scansRes.data);
      setStats(statsRes.data);
      setLoading(false);
    } catch (err) { console.error(err); }
  };

  useEffect(() => {
    fetchData();
    const interval = setInterval(fetchData, 3000);
    return () => clearInterval(interval);
  }, []);

  return (
    <div className="space-y-8 animate-in fade-in duration-500">
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <StatCard label="Total Scans" value={stats.total_scans} trend="Lifetime" />
        <StatCard label="Critical Issues" value={stats.critical_issues} trend="Action Required" color="text-red-400" />
        <StatCard label="Active Jobs" value={stats.active_jobs} trend="Live" color="text-blue-400" />
        <StatCard label="Platform Uptime" value="99.9%" trend="Stable" color="text-emerald-400" />
      </div>

      <div className="bg-[#0f172a] border border-slate-800 rounded-2xl p-6">
        <h3 className="text-lg font-semibold mb-6 flex items-center gap-2">
          <Activity className="text-blue-400" size={20} />
          Recent Activity
        </h3>
        <ScanTable scans={scans.slice(0, 5)} loading={loading} />
      </div>
    </div>
  );
};

const ScansPage = () => {
  const [scans, setScans] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  const fetchScans = () => {
    scanService.listScans().then(res => {
      setScans(res.data);
      setLoading(false);
    });
  };

  useEffect(() => {
    fetchScans();
    const interval = setInterval(fetchScans, 3000);
    return () => clearInterval(interval);
  }, []);

  const handleDelete = async (id: number) => {
    await scanService.deleteScan(id);
    fetchScans();
  };

  return (
    <div className="space-y-8 animate-in fade-in duration-500">
      <div className="flex items-center justify-between">
        <h2 className="text-2xl font-bold text-white">All Security Scans</h2>
        <span className="text-sm text-slate-500">{scans.length} total records</span>
      </div>
      <div className="bg-[#0f172a] border border-slate-800 rounded-2xl p-6">
        <ScanTable scans={scans} loading={loading} onDelete={handleDelete} />
      </div>
    </div>
  );
};

const FindingsPage = () => {
  const [findings, setFindings] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    scanService.listAllFindings().then(res => {
      setFindings(res.data);
      setLoading(false);
    });
  }, []);

  const filteredFindings = findings.filter(f => 
    f.title !== 'No Results' && 
    f.description !== 'No findings detected.'
  );

  return (
    <div className="space-y-8 animate-in fade-in duration-500">
      <h2 className="text-2xl font-bold text-white">Global Security Findings</h2>
      <div className="grid grid-cols-1 gap-4">
        {loading ? <Loader2 className="animate-spin text-blue-500 mx-auto" /> : 
         filteredFindings.length === 0 ? <p className="text-center text-slate-500 p-12 italic border border-dashed border-slate-800 rounded-xl">No vulnerabilities found yet. Everything looks secure!</p> :
         filteredFindings.map((f, i) => (
          <div key={i} className="bg-[#0f172a] border border-slate-800 p-5 rounded-xl flex items-start justify-between group hover:border-slate-600 transition-all">
            <div className="flex gap-4 items-start">
              <div className={`p-2 rounded-lg ${f.severity === 'high' || f.severity === 'critical' ? 'bg-red-500/10 text-red-500' : 'bg-blue-500/10 text-blue-500'}`}>
                <AlertCircle size={24} />
              </div>
              <div>
                <h4 className="font-bold text-slate-200 text-lg">{f.title}</h4>
                <p className="text-sm text-slate-400 mt-1 max-w-2xl break-words">
                  {f.description && f.description.length > 500 ? f.description.substring(0, 500) + '...' : f.description}
                </p>
                <div className="flex gap-3 mt-3">
                  <span className={`text-[10px] font-bold uppercase tracking-widest px-2 py-0.5 rounded border ${f.severity === 'high' ? 'border-red-500/30 text-red-400' : 'border-blue-500/30 text-blue-400'}`}>
                    {f.severity}
                  </span>
                  <span className="text-[10px] text-slate-500 font-mono">SCAN_ID: {f.scan_id}</span>
                </div>
              </div>
            </div>
            <Link to={`/scans/${f.scan_id}`} className="p-2 text-slate-500 hover:text-blue-400 transition-colors">
              <ExternalLink size={20} />
            </Link>
          </div>
        ))}
      </div>
    </div>
  );
};

const ScanTable = ({ scans, loading, onDelete }: any) => (
  <div className="overflow-x-auto">
    <table className="w-full text-sm text-left">
      <thead className="text-xs text-slate-500 uppercase bg-slate-900/50">
        <tr>
          <th className="px-6 py-3 rounded-l-lg">ID</th>
          <th className="px-6 py-3">Target</th>
          <th className="px-6 py-3">Type</th>
          <th className="px-6 py-3">Status</th>
          <th className="px-6 py-3">Progress</th>
          <th className="px-6 py-3 rounded-r-lg text-right">Actions</th>
        </tr>
      </thead>
      <tbody className="divide-y divide-slate-800">
        {loading && scans.length === 0 ? (
          <tr><td colSpan={6} className="py-12 text-center"><Loader2 className="animate-spin text-blue-500 mx-auto" /></td></tr>
        ) : scans.length === 0 ? (
          <tr><td colSpan={6} className="px-6 py-12 text-center text-slate-500 italic">No scans found.</td></tr>
        ) : scans.map((scan: any) => (
          <tr key={scan.id} className="hover:bg-slate-800/30 transition-colors group">
            <td className="px-6 py-4 font-mono text-slate-500">#{scan.id}</td>
            <td className="px-6 py-4">
               <div className="flex items-center gap-2">
                 <Globe size={14} className="text-slate-500" />
                 <span className="font-medium text-slate-200">{scan.target}</span>
               </div>
            </td>
            <td className="px-6 py-4">
              <span className="bg-slate-800 px-2 py-1 rounded text-[11px] font-mono uppercase text-slate-400">
                {scan.scan_type}
              </span>
            </td>
            <td className="px-6 py-4"><StatusBadge status={scan.status} /></td>
            <td className="px-6 py-4">
               <div className="flex items-center gap-3">
                 <div className="w-24 h-1.5 bg-slate-800 rounded-full overflow-hidden">
                    <div className="h-full bg-blue-500 transition-all duration-1000" style={{ width: `${scan.progress}%` }} />
                 </div>
                 <span className="text-[10px] text-slate-500">{scan.progress}%</span>
               </div>
            </td>
            <td className="px-6 py-4 text-right">
              <div className="flex items-center justify-end gap-3 opacity-0 group-hover:opacity-100 transition-opacity">
                <Link to={`/scans/${scan.id}`} className="text-blue-400 hover:text-blue-300">View</Link>
                {onDelete && (
                  <button onClick={() => onDelete(scan.id)} className="text-red-400/50 hover:text-red-400 transition-colors">
                    <Trash2 size={16} />
                  </button>
                )}
              </div>
            </td>
          </tr>
        ))}
      </tbody>
    </table>
  </div>
);

const ScanDetails = ({ id }: { id: string }) => {
  const [scan, setScan] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  const fetchScan = async () => {
    try {
      const res = await scanService.getScan(id);
      setScan(res.data);
      setLoading(false);
    } catch (err) { console.error(err); }
  };

  useEffect(() => {
    fetchScan();
    const interval = setInterval(() => {
      if (scan?.status === 'running' || scan?.status === 'pending') fetchScan();
    }, 3000);
    return () => clearInterval(interval);
  }, [id, scan?.status]);

  if (loading && !scan) return <div className="flex justify-center p-24"><Loader2 className="animate-spin text-blue-500" size={48} /></div>;
  if (!scan) return <div>Scan not found.</div>;

  return (
    <div className="space-y-8 animate-in slide-in-from-bottom-4 duration-500">
      <div className="flex items-center justify-between">
        <div>
          <h2 className="text-2xl font-bold text-white mb-1">Results for {scan.target} (Scan #{scan.id})</h2>
          <div className="flex items-center gap-3">
             <StatusBadge status={scan.status} />
             <span className="text-sm text-slate-500 capitalize">{scan.scan_type} Scan</span>
          </div>
        </div>
        <div className="text-right">
          <p className="text-xs text-slate-500 uppercase font-bold tracking-wider mb-1">Overall Progress</p>
          <div className="flex items-center gap-3">
            <div className="w-48 h-2 bg-slate-800 rounded-full overflow-hidden">
               <div className={`h-full transition-all duration-1000 ${scan.status === 'failed' ? 'bg-red-500' : 'bg-blue-600'}`} style={{ width: `${scan.progress}%` }} />
            </div>
            <span className="text-lg font-bold text-slate-200">{scan.progress}%</span>
          </div>
        </div>
      </div>

      {/* Live Console */}
      <div className="bg-[#0f172a] border border-slate-800 rounded-3xl overflow-hidden shadow-2xl">
        <div className="px-6 py-4 border-b border-slate-800 flex items-center justify-between bg-slate-900/50">
           <div className="flex items-center gap-3">
              <div className="flex gap-1.5">
                 <div className="w-3 h-3 rounded-full bg-red-500/50" />
                 <div className="w-3 h-3 rounded-full bg-yellow-500/50" />
                 <div className="w-3 h-3 rounded-full bg-green-500/50" />
              </div>
              <h3 className="text-sm font-mono text-slate-400 ml-2">sentinel_console --type {scan.scan_type}</h3>
           </div>
           <div className="flex items-center gap-2">
              <span className="flex h-2 w-2 rounded-full bg-green-500 animate-pulse" />
              <span className="text-[10px] font-mono text-slate-500 uppercase tracking-widest">Live Stream</span>
           </div>
        </div>
        <div className="p-6 h-[400px] overflow-y-auto font-mono text-sm space-y-1 bg-black/40 backdrop-blur-sm scrollbar-thin scrollbar-thumb-slate-700 scrollbar-track-transparent">
           {(scan.logs || "").split('\n').map((line: string, i: number) => (
              <div key={i} className="flex gap-4 group">
                 <span className="text-slate-600 w-12 text-right select-none opacity-50">{i + 1}</span>
                 <span className={`${line.includes('Error') ? 'text-red-400' : line.includes('Found') ? 'text-green-400' : line.includes('AI') ? 'text-blue-400' : 'text-slate-300'}`}>
                    {line}
                 </span>
              </div>
           ))}
           {scan.status === 'running' && (
              <div className="flex gap-4 animate-pulse">
                 <span className="text-slate-600 w-12 text-right select-none opacity-50">{(scan.logs || "").split('\n').length + 1}</span>
                 <span className="text-blue-500">▋</span>
              </div>
           )}
           {!(scan.logs) && scan.status !== 'completed' && (
              <div className="text-slate-600 italic">Initializing secure neural bridge...</div>
           )}
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        <div className="bg-[#0f172a] border border-slate-800 rounded-2xl p-6">
          <h3 className="text-lg font-semibold mb-4 text-blue-400">Raw Scan Output</h3>
          <pre className="bg-slate-950 p-4 rounded-xl text-xs font-mono text-slate-400 overflow-auto h-96 scrollbar-hide">
            {scan.raw_results ? (
              typeof scan.raw_results === 'string' ? scan.raw_results :
              Array.isArray(scan.raw_results) && scan.raw_results.length > 0 && (scan.raw_results[0].raw || scan.raw_results[0].description) ? 
              (scan.raw_results[0].raw || scan.raw_results[0].description) :
              JSON.stringify(scan.raw_results, null, 2)
            ) : "No output yet."}
          </pre>
        </div>

        <div className="bg-[#0f172a] border border-blue-900/30 bg-gradient-to-br from-[#0f172a] to-blue-900/10 rounded-2xl p-6 shadow-xl shadow-blue-500/5">
          <h3 className="text-lg font-semibold mb-4 text-blue-400 flex items-center gap-2">
            <Shield size={20} />
            AI Remediation Guide
          </h3>
          <div className="prose prose-invert max-w-none text-slate-300">
            {scan.remediation_guide ? (
              <div dangerouslySetInnerHTML={{ __html: scan.remediation_guide.replace(/\n/g, '<br/>') }} />
            ) : (
              <div className="space-y-4">
                <p className="italic text-slate-500 flex items-center gap-2">
                  <Loader2 size={16} className="animate-spin" />
                  AI analysis in progress...
                </p>
                <div className="h-4 bg-slate-800/50 rounded w-full animate-pulse" />
                <div className="h-4 bg-slate-800/50 rounded w-3/4 animate-pulse" />
                <div className="h-4 bg-slate-800/50 rounded w-5/6 animate-pulse" />
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};

// --- Modals ---

const NewScanModal = ({ isOpen, onClose, onCreated }: any) => {
  const [target, setTarget] = useState('');
  const [type, setType] = useState('nmap');
  const [submitting, setSubmitting] = useState(false);

  if (!isOpen) return null;

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setSubmitting(true);
    try {
      await scanService.createScan({ target, scan_type: type });
      onCreated();
      onClose();
    } catch (err) { console.error(err); } finally { setSubmitting(false); }
  };

  return (
    <div className="fixed inset-0 bg-slate-950/80 backdrop-blur-sm z-50 flex items-center justify-center p-4">
      <div className="bg-[#0f172a] border border-slate-800 rounded-2xl w-full max-w-md p-8 animate-in zoom-in-95 duration-200">
        <h3 className="text-xl font-bold mb-6 text-white">Launch New Scan</h3>
        <form onSubmit={handleSubmit} className="space-y-6">
          <div>
            <label className="block text-sm font-medium text-slate-400 mb-2">Target IP or Domain</label>
            <input required value={target} onChange={e => setTarget(e.target.value)} placeholder="e.g. example.com" className="w-full bg-slate-900 border border-slate-700 rounded-xl py-3 px-4 text-sm focus:ring-2 focus:ring-blue-500 outline-none text-white" />
          </div>
          <div>
            <label className="block text-sm font-medium text-slate-400 mb-2">Scan Tool</label>
            <select value={type} onChange={e => setType(e.target.value)} className="w-full bg-slate-900 border border-slate-700 rounded-xl py-3 px-4 text-sm focus:ring-2 focus:ring-blue-500 outline-none text-white">
              <option value="nmap">Nmap (Network Discovery)</option>
              <option value="trivy">Trivy (Container Vulns)</option>
              <option value="zap">ZAP (Web Security Scan)</option>
            </select>
          </div>
          <div className="flex gap-4 pt-4">
            <button type="button" onClick={onClose} className="flex-1 py-3 px-4 rounded-xl border border-slate-700 text-sm font-medium hover:bg-slate-800 transition-colors">Cancel</button>
            <button type="submit" disabled={submitting} className="flex-1 bg-blue-600 hover:bg-blue-500 text-white py-3 px-4 rounded-xl text-sm font-bold shadow-lg shadow-blue-500/20 disabled:opacity-50 flex items-center justify-center">
              {submitting ? <Loader2 className="animate-spin" size={20} /> : "Initialize Scan"}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
};

// --- Helpers ---

const StatusBadge = ({ status }: { status: string }) => {
  const styles: any = {
    running: "bg-blue-500/10 text-blue-400 border-blue-500/20",
    completed: "bg-emerald-500/10 text-emerald-400 border-emerald-500/20",
    failed: "bg-red-500/10 text-red-400 border-red-500/20",
    pending: "bg-slate-500/10 text-slate-400 border-slate-500/20",
  };
  return (
    <span className={`px-2.5 py-1 rounded-full text-[11px] font-bold uppercase tracking-wider border flex items-center gap-1.5 w-fit ${styles[status]}`}>
      {status === 'completed' && <CheckCircle2 size={12} />}
      {status === 'failed' && <AlertCircle size={12} />}
      {status === 'running' && <Loader2 size={12} className="animate-spin" />}
      {status}
    </span>
  );
};

const StatCard = ({ label, value, trend, color = "text-slate-200" }: any) => (
  <div className="bg-[#0f172a] border border-slate-800 rounded-2xl p-6 hover:border-slate-700 transition-colors group">
    <p className="text-slate-500 text-sm mb-1 group-hover:text-slate-400 transition-colors">{label}</p>
    <div className="flex items-end justify-between">
      <h2 className={`text-3xl font-bold ${color}`}>{value}</h2>
      <span className="text-xs text-slate-400 bg-slate-800 px-2.5 py-1 rounded-lg font-medium">{trend}</span>
    </div>
  </div>
);

// --- Main App ---

const AppContent = () => {
  const [isAuthenticated, setIsAuthenticated] = useState(!!localStorage.getItem('sentinel_token'));
  const [isModalOpen, setModalOpen] = useState(false);
  const [refreshKey, setRefreshKey] = useState(0);
  const navigate = useNavigate();

  const handleLogout = () => {
    localStorage.removeItem('sentinel_token');
    setIsAuthenticated(false);
    navigate('/');
  };

  if (!isAuthenticated) {
    return <LoginPage onLogin={() => setIsAuthenticated(true)} />;
  }

  return (
    <div className="flex h-screen bg-[#020617] text-slate-200 font-sans selection:bg-blue-500/30">
      <Sidebar onLogout={handleLogout} />
      <div className="flex-1 flex flex-col overflow-hidden">
        <Header onNewScan={() => setModalOpen(true)} />
        <div className="flex-1 overflow-auto p-8 max-w-7xl mx-auto w-full">
          <Routes>
            <Route path="/" element={<Dashboard key={refreshKey} />} />
            <Route path="/scans" element={<ScansPage key={refreshKey} />} />
            <Route path="/findings" element={<FindingsPage />} />
            <Route path="/scans/:id" element={<ScanDetailsWrapper />} />
            <Route path="*" element={<Navigate to="/" />} />
          </Routes>
        </div>
      </div>
      <NewScanModal 
        isOpen={isModalOpen} 
        onClose={() => setModalOpen(false)} 
        onCreated={() => setRefreshKey(k => k + 1)}
      />
    </div>
  );
};

const ScanDetailsWrapper = () => {
  const id = window.location.pathname.split('/').pop() || "";
  return <ScanDetails id={id} />;
};

const App = () => (
  <Router>
    <AppContent />
  </Router>
);

export default App;
