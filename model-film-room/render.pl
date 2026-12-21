use strict;
use warnings;
use utf8;
use open qw(:std :encoding(UTF-8));

sub short {
    my ($path) = @_;
    open my $f, '<', $path or die "$path: $!";
    local $/;
    return <$f>;
}
sub ticks {
    my ($v) = @_;
    $v =~ /\A0\.(\d{5})\z/ or die "Bad Brier field: $v";
    return 0 + $1;
}
sub number { sprintf '%.5f', $_[0] / 100000 }
sub signed {
    return sprintf '%+.5f', $_[0] / 100000;
}
my %groups = (men => [], women => []);
my %seen;
my $max_diff = 0;
my ($columns, @lines) = split /\n/, short('folds.tsv');
die 'Unexpected schema' unless $columns eq "division\tseason\tgames\tmargin\tstacked\tcalibrated";
for (@lines) {
    my ($group,$year,$n,@scores) = split /\t/;
    die 'Invalid or repeated row' unless exists($groups{$group}) && $year =~ /\A20\d{2}\z/
      && $n =~ /\A[1-9]\d*\z/ && @scores == 3 && !$seen{"$group-$year"}++;
    my ($base,$stack,$final) = map { ticks($_) } @scores;
    my $diff = $final - $stack;
    $max_diff = abs($diff) if abs($diff) > $max_diff;
    push @{$groups{$group}}, [$year,$n,$base,$stack,$final,$diff];
}
die 'Wrong fold count' unless @{$groups{men}} == 15 && @{$groups{women}} == 12 && $max_diff;
my $panels = '';
for my $group (qw(men women)) {
    my @rows = sort {$a->[0] <=> $b->[0]} @{$groups{$group}};
    my $title = $group eq 'men' ? 'Men' : 'Women';
    my @sums = (0,0,0);
    my ($better,$ties) = (0,0);
    my $timeline = '';
    for (@rows) {
        my ($year,$games,$base,$stack,$final,$diff) = @$_;
        $sums[0] += $base; $sums[1] += $stack; $sums[2] += $final;
        $better++ if $diff < 0; $ties++ if $diff == 0;
        my $width = sprintf '%.3f', 49 * abs($diff) / $max_diff;
        my $direction = $diff < 0 ? 'helps' : $diff > 0 ? 'hurts' : 'tie';
        my $who = $diff < 0 ? 'Lower error' : $diff > 0 ? 'Higher error' : 'No change at displayed precision';
        my $gap = signed($diff);
        my ($b,$s,$f) = map { number($_) } ($base,$stack,$final);
        $timeline .= qq{<details><summary><span class="year">$year</span><span class="track" aria-hidden="true"><span class="bar $direction" style="--width:$width%"></span></span><span class="gap">$gap <span class="sr">. $who</span></span></summary><dl aria-label="$year saved fold values"><div><dt>Games</dt><dd>$games</dd></div><div><dt>Margin only</dt><dd>$b</dd></div><div><dt>Stacked</dt><dd>$s</dd></div><div><dt>Calibrated</dt><dd>$f</dd></div></dl></details>\n};
    }
    my $n = scalar(@rows);
    my ($b,$s,$f) = map { number($_ / $n) } @sums;
    my $scale = signed($max_diff);
    $panels .= qq{<section id="$group" tabindex="-1" aria-labelledby="$group-head">
<h2 id="$group-head">$title<span>$better of $n seasons improved vs stack</span></h2>
<p>Mean across seasons: margin only <b>$b</b> · stacked <b>$s</b> · calibrated <b>$f</b>.</p>
<div class="axis"><span>Season</span><span>Lower error ← <b>0</b> → Higher error</span><span>Δ Brier</span></div>
$timeline<p class="fine">The same ±$scale scale is used for both divisions. All displayed metrics are from saved historical folds.</p></section>};
}
$panels =~ s/±\+/±/g;
my $shell = short('shell.html');
my $css = short('chalk.css');
$shell =~ s/\{\{CSS\}\}/$css/ or die 'Missing CSS marker';
$shell =~ s/\{\{PANELS\}\}/$panels/ or die 'Missing panels marker';
open my $out, '>', 'index.html' or die $!;
print {$out} $shell;
close $out or die $!;
