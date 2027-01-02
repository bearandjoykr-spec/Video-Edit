import {Tricky, TR_FRAMES} from './Tricky';
import {ThatsAShame, TS_FRAMES} from './ThatsAShame';
import {YeongyuMark, YM_FRAMES} from './YeongyuMark';
import {ItHappens, IH_FRAMES} from './ItHappens';
import {Christmas, XM_FRAMES} from './Christmas';
import {TravelWords, TW_FRAMES} from './TravelWords';
import React from 'react';
import {SmallTalk, TalkPlan} from './SmallTalk';
import talkPlan from './smalltalk.json';
import {AbsoluteFill, Composition, interpolate, useCurrentFrame} from 'remotion';
import {BearJoyReel, Plan} from './BearJoyReel';
import {PaperThink} from './PaperThink';
import {HPBritish, HPPlan} from './HPBritish';
import {VBMirror, VBPlan} from './VBMirror';
import {BookDay3, BookPlan} from './BookDay3';
import bookPlan from './bookday3.json';
import vbPlan from './vbmirror.json';
import hpPlan from './hpbritish.json';
import {PreplyIntro, PreplyPlan} from './PreplyIntro';
import preplyPlan from './preplyintro.json';
import {AfterSchool} from './AfterSchool';
import {HomeEnglish} from './HomeEnglish';
import {Bookshelf, D42} from './Bookshelf';
import {AdultYeongyu} from './AdultYeongyu';
import {MomEnglish, ME_FRAMES} from './MomEnglish';
import {AdultPromo, PR} from './AdultPromo';
import {AdultRecruit2} from './AdultRecruit2';
import {AdultRecruit3} from './AdultRecruit3';
import {NewYear27} from './NewYear27';
import {TravelGame, TG_FRAMES} from './TravelGame';
import {TravelStory} from './TravelStory';
import ny27Plan from './newyear27.json';
import {Phrases27} from './Phrases27';
import ph27Plan from './phrases27.json';
import {EyuStarve, EYU_FRAMES} from './EyuStarve';
import {Honjat, HJ_FRAMES} from './Honjat';
import {Bothered, BotheredList, BO_FRAMES} from './Bothered';
import {ParentList} from './ParentList';
import {ParentReel, PA_FRAMES} from './ParentReel';
import {Rude, RU_FRAMES} from './Rude';
import {RudeRepeat, RR_FRAMES, RR2_FRAMES, RR3_FRAMES} from './RudeRepeat';
import {RudeList} from './RudeList';
import {AdultLux, LUX_FRAMES} from './AdultLux';
import {BusStop, Classroom} from './KinderBG';
import adult3Plan from './adult3.json';
import adult2Plan from './adult2.json';
import {CurriculumPage, HtmlShot} from './CurriculumPage';
import adultPlan from './adult.json';
import day41plan from './day41.json';
import day40plan from './day40.json';
import ptPlan from './paperthink.json';
import shortPlan from '../../projects/2026-11-confidence/versions/short/timeline.json';
import fullPlan from '../../projects/2026-11-confidence/versions/full/timeline.json';
import {BearJoyReelV2, PlanV2} from './BearJoyReelV2';
import shortV2 from '../../projects/2026-11-confidence/versions/short/timeline_v2.json';
import fullV2 from '../../projects/2026-11-confidence/versions/full/timeline_v2.json';
import day24 from '../../projects/2026-11-day24-early-english/versions/main/timeline_v2.json';
import {BearJoyClass, ClassPlan} from './BearJoyClass';
import day5main from '../../projects/2026-11-firststeps-day5/versions/main/timeline_class.json';
import day5demo from '../../projects/2026-11-firststeps-day5/versions/demo/timeline_class.json';
import day24tight from '../../projects/2026-11-day24-early-english/versions/tight/timeline_v2.json';
import day25 from '../../projects/2026-11-day25-kyobo/versions/main/timeline_v2.json';
import day28 from '../../projects/2026-11-day28-questions/versions/main/timeline_v2.json';
import accentq from '../../projects/2026-11-accent-question/versions/main/timeline_v2.json';
import day32 from '../../projects/2026-11-day32-stroller/versions/main/timeline_v2.json';
import spicy from '../../projects/2026-11-mark-spicy/versions/main/timeline_v2.json';
import day32books from '../../projects/2026-11-day32-books/versions/main/timeline_v2.json';
import day33 from '../../projects/2026-11-day33-outdoor/versions/main/timeline.json';
import {OutdoorEnglish, OutdoorPlan} from './OutdoorEnglish';
import day34 from '../../projects/2026-11-day34-bookguide/versions/main/timeline.json';
import {BookGuide, GuidePlan} from './BookGuide';
import joytop3 from '../../projects/2026-11-joy-top3/versions/main/timeline.json';
import {JoyTop3Reel, Top3Plan} from './JoyTop3Reel';

import {BearJoyClass as BearJoyClassDay1, ClassPlan as ClassPlanDay1} from './BearJoyClassDay1';
import day1 from '../../projects/2026-11-day1-class/versions/main/timeline.json';

import {BearJoyWelcome, WelcomePlan} from './BearJoyWelcome';
import {Day29Magic, Day29Plan} from './Day29Magic';
import day29 from '../../projects/2026-11-day29-christmas-phrases/versions/main/plan.json';
import day29ja from '../../projects/2026-11-day29-christmas-phrases/versions/ja/plan.json';
import day0 from '../../projects/2026-11-day0-welcome/versions/main/timeline.json';

import {BearJoyWelcomeReel, WelcomeReelPlan} from './BearJoyWelcomeReel';
import reelUse from '../../projects/2026-11-welcome-reels/versions/use/timeline.json';
import reelPerfect from '../../projects/2026-11-welcome-reels/versions/perfect/timeline.json';
import reelBear from '../../projects/2026-11-welcome-reels/versions/bearvoice/timeline.json';

import {BearJoyPromo, PromoPlan} from './BearJoyPromo';
import promoA from '../../projects/2026-11-day1-promos/versions/kkakkung/timeline.json';
import promoB from '../../projects/2026-11-day1-promos/versions/three-phrases/timeline.json';
import promoC from '../../projects/2026-11-day1-promos/versions/mistakes-ok/timeline.json';

import {LittleStepsAd, AdPlan} from './LittleStepsAd';
import {ExpoPromo, ExpoPlan} from './ExpoPromo';
import {TopThree, TopPlan, TopThreeCover} from './TopThree';
import {Checklist, CheckPlan} from './Checklist';
import day37 from './day37.json';
import day38 from './day38.json';
import {ConsultNote, NotePlan} from './ConsultNote';
import day39 from './day39.json';
import day40 from './day40.json';
import day36 from './day36.json';
import day35 from './day35.json';
import day1ad from '../../projects/2026-11-day1-ad/versions/main/timeline.json';

const Hello: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{background: '#111', justifyContent: 'center', alignItems: 'center'}}>
      <h1 style={{color: 'white', fontSize: 100, opacity: interpolate(f, [0, 30], [0, 1])}}>Ready to edit</h1>
    </AbsoluteFill>
  );
};

const promo = (id: string, plan: PromoPlan) => (
  <Composition id={id} component={BearJoyPromo} durationInFrames={plan.frames} fps={30} width={1080} height={1920} defaultProps={{plan}} />
);

const wReel = (id: string, plan: WelcomeReelPlan) => (
  <Composition id={id} component={BearJoyWelcomeReel} durationInFrames={plan.frames} fps={30} width={1080} height={1920} defaultProps={{plan}} />
);

const reel = (id: string, plan: Plan) => (
  <Composition id={id} component={BearJoyReel} durationInFrames={plan.frames} fps={plan.fps} width={1080} height={1920}
    defaultProps={{plan}} />
);

const classVideo = (id: string, plan: ClassPlan) => (
  <Composition id={id} component={BearJoyClass} durationInFrames={plan.frames} fps={plan.fps} width={1920} height={1080}
    defaultProps={{plan}} />
);

const reelV2 = (id: string, plan: PlanV2) => (
  <Composition id={id} component={BearJoyReelV2} durationInFrames={plan.frames} fps={plan.fps} width={1080} height={1920}
    defaultProps={{plan}} />
);

import {SmallTalkCards, STC_FRAMES} from './SmallTalkCards';
export const Root: React.FC = () => (
  <>
    <Composition id="Hello" component={Hello} durationInFrames={60} fps={30} width={1280} height={720} />
    {reel('ConfidenceShort', shortPlan as Plan)}
    {reel('ConfidenceFull', fullPlan as Plan)}
    {reelV2('ConfidenceShortV2', shortV2 as unknown as PlanV2)}
    {reelV2('ConfidenceFullV2', fullV2 as unknown as PlanV2)}
    {reelV2('Day24', day24 as unknown as PlanV2)}
    {classVideo('Day5Class', day5main as unknown as ClassPlan)}
    {classVideo('Day5ClassDemo', day5demo as unknown as ClassPlan)}
    {reelV2('Day24Tight', day24tight as unknown as PlanV2)}
    {reelV2('Day25', day25 as unknown as PlanV2)}
    {reelV2('Day28', day28 as unknown as PlanV2)}
    {reelV2('Day32', day32 as unknown as PlanV2)}
    {reelV2('MarkSpicy', spicy as unknown as PlanV2)}
    <Composition id="Day36" component={TopThree} durationInFrames={(day36 as unknown as TopPlan).frames} fps={30} width={1080} height={1920} defaultProps={{plan: day36 as unknown as TopPlan}} />
    <Composition id="Day37" component={Checklist} durationInFrames={(day37 as unknown as CheckPlan).frames} fps={30} width={1080} height={1920} defaultProps={{plan: day37 as unknown as CheckPlan}} />
    <Composition id="Day39" component={ConsultNote} durationInFrames={(day39 as unknown as NotePlan).frames} fps={30} width={1080} height={1920} defaultProps={{plan: day39 as unknown as NotePlan}} />
    <Composition id="Day40" component={ConsultNote} durationInFrames={(day40 as unknown as NotePlan).frames} fps={30} width={1080} height={1920} defaultProps={{plan: day40 as unknown as NotePlan}} />
    <Composition id="Day38" component={ConsultNote} durationInFrames={(day38 as unknown as NotePlan).frames} fps={30} width={1080} height={1920} defaultProps={{plan: day38 as unknown as NotePlan}} />
    <Composition id="Day36Cover" component={TopThreeCover} durationInFrames={1} fps={30} width={1080} height={1920} defaultProps={{day: 36}} />
    <Composition id="Day35" component={ExpoPromo} durationInFrames={(day35 as unknown as ExpoPlan).frames} fps={30} width={1080} height={1920} defaultProps={{plan: day35 as unknown as ExpoPlan}} />
    <Composition id="Day34" component={BookGuide} durationInFrames={(day34 as unknown as GuidePlan).frames} fps={30} width={1080} height={1920} defaultProps={{plan: {...(day34 as unknown as GuidePlan), showVo: true}}} />
    <Composition id="Day33" component={OutdoorEnglish} durationInFrames={(day33 as unknown as OutdoorPlan).frames} fps={30} width={1080} height={1920} defaultProps={{plan: day33 as unknown as OutdoorPlan}} />
    {reelV2('Day32Books', day32books as unknown as PlanV2)}
    {reelV2('AccentQ', accentq as unknown as PlanV2)}
    <Composition id="JoyTop3" component={JoyTop3Reel} durationInFrames={(joytop3 as unknown as Top3Plan).frames} fps={30} width={1080} height={1920} defaultProps={{plan: joytop3 as unknown as Top3Plan}} />
    {wReel('ReelUse', reelUse as unknown as WelcomeReelPlan)}
    {wReel('ReelPerfect', reelPerfect as unknown as WelcomeReelPlan)}
    {wReel('ReelBearVoice', reelBear as unknown as WelcomeReelPlan)}
    <Composition id="Day1Ad" component={LittleStepsAd} durationInFrames={(day1ad as unknown as AdPlan).frames} fps={30} width={1080} height={1920} defaultProps={{plan: day1ad as unknown as AdPlan}} />
    {promo('PromoKkakkung', promoA as unknown as PromoPlan)}
    {promo('PromoThreePhrases', promoB as unknown as PromoPlan)}
    {promo('PromoMistakesOk', promoC as unknown as PromoPlan)}
    <Composition id="Day1Class" component={BearJoyClassDay1} durationInFrames={(day1 as unknown as ClassPlanDay1).frames} fps={30} width={1920} height={1080}
      defaultProps={{plan: day1 as unknown as ClassPlanDay1}} />
    <Composition id="Day0Welcome" component={BearJoyWelcome} durationInFrames={(day0 as unknown as WelcomePlan).frames} fps={30} width={1920} height={1080}
      defaultProps={{plan: day0 as unknown as WelcomePlan}} />
    <Composition id="Day29" component={Day29Magic} durationInFrames={(day29 as unknown as Day29Plan).frames} fps={30} width={1080} height={1920}
      defaultProps={{plan: day29 as unknown as Day29Plan}} />
    <Composition id="Day29JA" component={Day29Magic} durationInFrames={(day29ja as unknown as Day29Plan).frames} fps={30} width={1080} height={1920}
      defaultProps={{plan: day29ja as unknown as Day29Plan}} />
      <Composition id="HtmlShot" component={HtmlShot} durationInFrames={1} fps={30} width={2000} height={1700} defaultProps={{name: 'Main', w: 2000, h: 1700}}
        calculateMetadata={({props}) => ({width: props.w, height: props.h})} />
      <Composition id="ItHappens" component={ItHappens} durationInFrames={IH_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="Tricky" component={Tricky} durationInFrames={TR_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="ThatsAShame" component={ThatsAShame} durationInFrames={TS_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="YeongyuMark" component={YeongyuMark} durationInFrames={YM_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="Christmas" component={Christmas} durationInFrames={XM_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="TravelWords" component={TravelWords} durationInFrames={TW_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="CurriculumPage" component={CurriculumPage} durationInFrames={1} fps={30} width={1080} height={1350} defaultProps={{name: 'Main'}} />
      <Composition id="MomEnglish" component={MomEnglish} durationInFrames={ME_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="AdultYeongyu" component={AdultYeongyu} durationInFrames={adultPlan.frames} fps={30} width={1080} height={1920} />
      <Composition id="AdultRecruit2" component={AdultRecruit2} durationInFrames={adult2Plan.frames} fps={30} width={1080} height={1920} />
      <Composition id="KinderClassroom" component={Classroom} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="KinderBus" component={BusStop} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="AdultRecruit3" component={AdultRecruit3} durationInFrames={adult3Plan.frames} fps={30} width={1080} height={1920} />
      <Composition id="NewYear27" component={NewYear27} durationInFrames={ny27Plan.frames} fps={30} width={1080} height={1920} />
      <Composition id="Phrases27" component={Phrases27} durationInFrames={ph27Plan.frames} fps={30} width={1080} height={1920} />
      <Composition id="EyuStarve" component={EyuStarve} durationInFrames={EYU_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="Honjat" component={Honjat} durationInFrames={HJ_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="Bothered" component={Bothered} durationInFrames={BO_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="BotheredList" component={BotheredList} durationInFrames={1} fps={30} width={1080} height={1350} />
      <Composition id="ParentList" component={ParentList} durationInFrames={1} fps={30} width={1080} height={1350} />
      <Composition id="ParentReel" component={ParentReel} durationInFrames={PA_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="Rude" component={Rude} durationInFrames={RU_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="RudeRepeat" component={RudeRepeat} durationInFrames={RR_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="RudeRepeat2" component={RudeRepeat} durationInFrames={RR2_FRAMES} fps={30} width={1080} height={1920} defaultProps={{part: 2}} />
      <Composition id="RudeRepeatFull" component={RudeRepeat} durationInFrames={RR3_FRAMES} fps={30} width={1080} height={1920} defaultProps={{part: 3}} />
      <Composition id="AdultLux" component={AdultLux} durationInFrames={LUX_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="RudeList" component={RudeList} durationInFrames={1} fps={30} width={1080} height={1350} />
      <Composition id="AdultPromo" component={AdultPromo} durationInFrames={Math.round(PR.duration * 30)} fps={30} width={1080} height={1920} />
      <Composition id="Day42" component={Bookshelf} durationInFrames={Math.round(D42.duration * 30)} fps={30} width={1080} height={1920} />
      <Composition id="Day41" component={HomeEnglish} durationInFrames={day41plan.frames} fps={30} width={1080} height={1920} />
      <Composition id="Day40Phrases" component={AfterSchool} durationInFrames={day40plan.frames} fps={30} width={1080} height={1920} />
      <Composition id="BookDay3" component={BookDay3} durationInFrames={(bookPlan as unknown as BookPlan).frames} fps={30} width={1080} height={1920} defaultProps={{plan: bookPlan as unknown as BookPlan}} />
      <Composition id="VBMirror" component={VBMirror} durationInFrames={(vbPlan as unknown as VBPlan).frames} fps={30} width={1080} height={1920} defaultProps={{plan: vbPlan as unknown as VBPlan}} />
      <Composition id="HPBritish" component={HPBritish} durationInFrames={(hpPlan as unknown as HPPlan).frames} fps={30} width={1080} height={1920} defaultProps={{plan: hpPlan as unknown as HPPlan}} />
      <Composition id="PreplyIntro" component={PreplyIntro} durationInFrames={(preplyPlan as unknown as PreplyPlan).frames} fps={30} width={1920} height={1080} defaultProps={{plan: preplyPlan as unknown as PreplyPlan, subtitles: true}} />
      <Composition id="PaperThink" component={PaperThink} durationInFrames={ptPlan.frames} fps={30} width={1080} height={1920} />
      <Composition id="SmallTalk" component={SmallTalk} durationInFrames={(talkPlan as unknown as TalkPlan).frames} fps={30} width={1080} height={1920} defaultProps={{plan: talkPlan as unknown as TalkPlan}} />
      <Composition id="TravelStory" component={TravelStory} durationInFrames={1} fps={30} width={1080} height={1920} defaultProps={{slide: 0}} />
      <Composition id="SmallTalkCards" component={SmallTalkCards} durationInFrames={STC_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="TravelGame1" component={TravelGame} durationInFrames={TG_FRAMES} fps={30} width={1080} height={1920} />
    </>
);
