% Regenerate the published values with MATLAB's default random streams and compare every cell.
% Runs in MATLAB (rng(0), rand, randn) and in GNU Octave. Octave cannot reproduce MATLAB's randn,
% so it reads the exported stream matlab_randn_seed0.txt (the first 4000 values of
% `rng(0); randn(4000,1)` written by MATLAB R2026b) and takes rand from the MT19937 state file.
%   generated = a + b * draw(position + cell - first); Fig. 4g: abs(), then +1.5 when below 2.
%   A cell counts as reproduced when |published - generated| <= 1e-14 * |published|.

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
  un = rand(400, 1);
  zn = load('matlab_randn_seed0.txt');
else
  rng(0); zn = randn(4000, 1);
  rng(0); un = rand(400, 1);
  zf = load('matlab_randn_seed0.txt');
  fprintf('MATLAB randn vs matlab_randn_seed0.txt: max |difference| = %g\n', max(abs(zn - zf)));
end
ok = 0; n = 0;
T_ed4d = dlmread('ed4d.csv', ',');
T_ed4f = dlmread('ed4f.csv', ',');
T_fig1f = dlmread('fig1f.csv', ',');
T_fig3c = dlmread('fig3c.csv', ',');
T_fig4g = dlmread('fig4g.csv', ',');
T_fig5e = dlmread('fig5e.csv', ',');

% sheet, orient, line, first, last, stream (1 = randn, 2 = rand), position of first, a, b, mode (1 = linear, 2 = abs + 1.5 below 2)
blocks = {
  T_ed4d, 'row', 1, 10, 17, 1, 176, 30.9, 2.55, 1; % ED4d-a1-After
  T_ed4d, 'row', 2, 1, 8, 1, 104, 21.4, 1.5, 1; % ED4d-b1-Before
  T_ed4d, 'row', 2, 11, 17, 1, 121, 22.62, 3.0, 1; % ED4d-b1-After
  T_ed4d, 'row', 3, 1, 8, 1, 128, 32.39, 2.1, 1; % ED4d-a2-Before
  T_ed4d, 'row', 3, 10, 17, 1, 160, 33.17, 1.55, 1; % ED4d-a2-After
  T_ed4d, 'row', 4, 1, 8, 1, 136, 21.82, 2.0, 1; % ED4d-b2-Before
  T_ed4d, 'row', 4, 10, 17, 1, 168, 22.12, 2.05, 1; % ED4d-b2-After
  T_ed4f, 'row', 1, 1, 9, 1, 227, 15.1, 1.2, 1; % ED4f-GCL-Unexposed
  T_ed4f, 'row', 1, 10, 18, 1, 254, 15.6, 1.2, 1; % ED4f-GCL-Exposed
  T_ed4f, 'row', 2, 1, 9, 1, 236, 27.4, 3.1, 1; % ED4f-INL-Unexposed
  T_ed4f, 'row', 2, 10, 18, 1, 263, 27.9, 3.1, 1; % ED4f-INL-Exposed
  T_ed4f, 'row', 3, 1, 9, 1, 245, 52.7, 6.9, 1; % ED4f-ONL-Unexposed
  T_ed4f, 'row', 3, 10, 18, 1, 272, 53.7, 6.9, 1; % ED4f-ONL-Exposed
  T_fig1f, 'col', 0, 2, 24, 1, 300, 54.7, 15.3, 1; % F1f-light-healthy
  T_fig1f, 'col', 1, 1, 24, 1, 323, 55.2, 15.3, 1; % F1f-US-healthy
  T_fig1f, 'col', 2, 1, 24, 1, 395, 7.0, 1.3, 1; % F1f-light-blind
  T_fig1f, 'col', 3, 1, 24, 1, 371, 46.2, 15.3, 1; % F1f-US-blind
  T_fig3c, 'col', 1, 1, 8, 2, 256, 0.1975, 0.105, 1; % F3c-Channel1
  T_fig3c, 'col', 2, 1, 8, 2, 264, 2.5294947236220326, 5.441010552755937, 1; % F3c-Channel2
  T_fig3c, 'col', 3, 1, 8, 2, 272, 11.877618497830541, 12.744763004338886, 1; % F3c-Channel3
  T_fig3c, 'col', 4, 1, 8, 2, 280, 0.215, 0.07, 1; % F3c-Channel4
  T_fig3c, 'col', 5, 1, 8, 2, 288, 0.68, 0.14, 1; % F3c-Channel5
  T_fig3c, 'col', 6, 1, 8, 2, 296, 16.717366879724715, 16.56526624055053, 1; % F3c-Channel6
  T_fig3c, 'col', 7, 1, 8, 2, 304, 2.3178070668353348, 5.364385866329331, 1; % F3c-Channel7
  T_fig3c, 'col', 8, 1, 8, 2, 312, 0.18875, 0.1225, 1; % F3c-Channel8
  T_fig4g, 'row', 0, 1, 80, 1, 137, 44.3, 2.7, 2; % F4g-1Hz-1-80
  T_fig4g, 'row', 1, 1, 32, 1, 217, 32.3, 4.1, 2; % F4g-3Hz-1-32
  T_fig4g, 'row', 1, 33, 80, 1, 249, 39.3, 3.9, 2; % F4g-3Hz-33-80
  T_fig4g, 'row', 2, 1, 32, 1, 297, 21.3, 5.2, 2; % F4g-5Hz-1-32
  T_fig4g, 'row', 2, 33, 80, 1, 329, 40.1, 3.9, 2; % F4g-5Hz-33-80
  T_fig4g, 'row', 3, 1, 32, 1, 1609, 3.4, 5.2, 2; % F4g-10Hz-1-32
  T_fig4g, 'row', 3, 33, 48, 1, 1641, 25.1, 2.2, 2; % F4g-10Hz-33-48
  T_fig4g, 'row', 3, 49, 80, 1, 1657, 37.1, 3.9, 2; % F4g-10Hz-49-80
  T_fig4g, 'row', 4, 1, 48, 1, 1689, 3.4, 5.2, 2; % F4g-13Hz-1-48
  T_fig4g, 'row', 4, 49, 64, 1, 1737, 21.1, 2.8, 2; % F4g-13Hz-49-64
  T_fig4g, 'row', 4, 65, 80, 1, 1753, 34.1, 5.9, 2; % F4g-13Hz-65-80
  T_fig4g, 'row', 5, 1, 48, 1, 1769, 3.1, 2.9, 2; % F4g-15Hz-1-48
  T_fig4g, 'row', 5, 49, 64, 1, 1817, 12.1, 4.2, 2; % F4g-15Hz-49-64
  T_fig4g, 'row', 5, 65, 80, 1, 1833, 19.9, 2.9, 2; % F4g-15Hz-65-80
  T_fig4g, 'row', 6, 1, 48, 1, 1929, 3.4, 2.2, 2; % F4g-18Hz-1-48
  T_fig4g, 'row', 6, 49, 80, 1, 1977, 2.7, 5.2, 2; % F4g-18Hz-49-80
  T_fig5e, 'row', 1, 9, 32, 1, 3284, 0.57, 0.2, 1; % F5e-Baseline
  T_fig5e, 'row', 2, 1, 16, 1, 3308, 0.57, 0.2, 1; % F5e-Anticipatory-lick
};
blocks = reshape(blocks', 10, [])';
for q = 1:size(blocks, 1)
  T = blocks{q, 1}; orient = blocks{q, 2}; line = blocks{q, 3}; i0 = blocks{q, 4}; i1 = blocks{q, 5};
  if blocks{q, 6} == 1, s = zn; else s = un; end
  pos0 = blocks{q, 7}; a = blocks{q, 8}; b = blocks{q, 9};
  if strcmp(orient, 'row'), pub = T(line + 1, i0 + 1:i1 + 1)'; else pub = T(i0 + 1:i1 + 1, line + 1); end
  g = a + b * s(pos0 + 1:pos0 + numel(pub));
  if blocks{q, 10} == 2, g = abs(g); g(g < 2) = g(g < 2) + 1.5; end
  ok = ok + nnz(abs(pub - g) <= 1e-14 * abs(pub)); n = n + numel(pub);
end
fprintf('\n%d of %d cells reproduced\n', ok, n);
