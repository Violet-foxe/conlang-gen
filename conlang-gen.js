const fullFile = document.getElementById("full-file-container");
const allRules = document.getElementById("all-rules");
const fileCheck = document.getElementById('full-file-check');
const defaults = document.getElementById('defaults').value;
const allDefaults = document.getElementById('defaults');
const genButton = document.getElementById("generate-button");
const clearButton = document.getElementById("clear-button");
const wordList = document.getElementById("word-list");
const fileList = document.getElementById("file-list");
const fileInfo = document.getElementById("full-file-text");

// use file or use rules
fileCheck.addEventListener('change', () => {
    fullFile.classList.toggle('hide');
    allRules.classList.toggle('hide');
});

// button clicks
genButton.addEventListener("click", Generate);
function Generate() {
    // console.log("Generate()");
    let ruleList
    if (fileCheck.checked) {
        ruleList = GetFile();
    } else {
        ruleList = GetInfo();
    }

    // console.log(`Generate ruleList: ${ruleList}`);
    const wordRules = ruleList[0];
    const sylRules = ruleList[1];
    const sepSounds = ruleList[2];
    const exList = ruleList[3];
    const allSounds = ruleList[4];

    const ic = sepSounds[0];
    const v = sepSounds[1];
    const fc = sepSounds[2];
    const t = sepSounds[3];
    const sb = sepSounds[4];
    const c = sepSounds[5];

    // words to be put into a loop that checks things
    let wordNum = document.getElementById("word-num").valueAsNumber;
    if (wordNum < 0) { wordNum = 0 }

    for (let i = 0; i < wordNum; i++) {
        // generate the word
        word = TestWord(ruleList);
        // send the word to the page
        wordOutput = `<p>${word}</p>`
        wordList.innerHTML += wordOutput
    }

    // information for exporting
    const fileOutput = `
        <p>${wordRules}|${sylRules}|${ic}|${v}|${fc}|${t}|${c}|${exList}</p>
    `;
    fileList.innerHTML = fileOutput;
}
clearButton.addEventListener("click", Clear);
function Clear() {
    wordList.textContent = "";
}

// get and send info
function GetInfo() {
    // console.log("getInfo()");
    // COLLECT ALL THE INFORMATION

    // word min max rules
    // syllable length
    let wordSylMin = document.getElementById("word-syl-min").valueAsNumber;
    if (wordSylMin < 1) { wordSylMin = 1 };
    if (wordSylMin > 50) { wordSylMin = 50 };
    let wordSylMax = document.getElementById("word-syl-max").valueAsNumber;
    if (wordSylMax < 1) { wordSylMax = 1 };
    if (wordSylMax > 50) { wordSylMax = 50 };
    if (wordSylMin > wordSylMax) { wordSylMin = wordSylMax }
    // letter length
    let wordLetterMin = document.getElementById("word-letter-min").valueAsNumber;
    if (wordLetterMin < 1) { wordLetterMin = 1 };
    if (wordLetterMin > 50) { wordLetterMin = 50 };
    let wordLetterMax = document.getElementById("word-letter-max").valueAsNumber;
    if (wordLetterMax < 1) { wordLetterMax = 1 };
    if (wordLetterMax > 50) { wordLetterMax = 50 };
    if (wordLetterMin > wordLetterMax) { wordLetterMin = wordLetterMax }

    // ruleList word rules
    const wordSylRules = [wordSylMin, wordSylMax];
    const wordLetterRules = [wordLetterMin, wordLetterMax];
    const wordRules = [wordSylRules, wordLetterRules];

    // syllable min max rules
    // initial consonant
    let icSylMin = document.getElementById("ic-syl-min").valueAsNumber;
    if (icSylMin < 0) { icSylMin = 0 };
    if (icSylMin > 10) { icSylMin = 10 };
    let icSylMax = document.getElementById("ic-syl-max").valueAsNumber;
    if (icSylMax < 0) { icSylMax = 0 };
    if (icSylMax > 10) { icSylMax = 10 };
    if (icSylMin > icSylMax) { icSylMin = icSylMax };
    // vowel
    let vSylMin = document.getElementById("v-syl-min").valueAsNumber;
    if (vSylMin < 0) { vSylMin = 0 };
    if (vSylMin > 10) { vSylMin = 10 };
    let vSylMax = document.getElementById("v-syl-max").valueAsNumber;
    if (vSylMax < 0) { vSylMax = 0 };
    if (vSylMax > 10) { vSylMax = 10 };
    if (vSylMin > vSylMax) { vSylMin = vSylMax };
    // final consonant
    let fcSylMin = document.getElementById("fc-syl-min").valueAsNumber;
    if (fcSylMin < 0) { fcSylMin = 0 };
    if (fcSylMin > 10) { fcSylMin = 10 };
    let fcSylMax = document.getElementById("fc-syl-max").valueAsNumber;
    if (fcSylMax < 0) { fcSylMax = 0 };
    if (fcSylMax > 10) { fcSylMax = 10 };
    if (fcSylMin > fcSylMax) { fcSylMin = fcSylMax };
    // tone
    let tSylMin = document.getElementById("t-syl-min").valueAsNumber;
    if (tSylMin < 0) { tSylMin = 0 };
    if (tSylMin > 10) { tSylMin = 10 };
    let tSylMax = document.getElementById("t-syl-max").valueAsNumber;
    if (tSylMax < 0) { tSylMax = 0 };
    if (tSylMax > 10) { tSylMax = 10 };
    if (tSylMin > tSylMax) { tSylMin = tSylMax };

    // sylbreak
    const sylBreak = document.getElementById("syl-break").value;

    // sound rules lists
    const icRules = [icSylMin, icSylMax];
    const vRules = [vSylMin, vSylMax];
    const fcRules = [fcSylMin, fcSylMax];
    const tRules = [tSylMin, tSylMax];
    const sylRules = [icRules, vRules, fcRules, tRules, sylBreak];

    // sounds
    const cSounds = document.getElementById("c-sounds").value;
    const icSounds = document.getElementById("ic-sounds").value;
    const vSounds = document.getElementById("v-sounds").value;
    const fcSounds = document.getElementById("fc-sounds").value;
    const tSounds = document.getElementById("t-sounds").value;
    const exSounds = document.getElementById("ex-sounds").value;

    // parse the lists to get the sounds
    const allConsList = ParseList(cSounds, " ");
    const iConsList = ParseList(icSounds, " ");
    const fConsList = ParseList(fcSounds, " ");
    const vowelsList = ParseList(vSounds, " ");
    const tonesList = ParseList(tSounds, " ");
    const exList = ParseList(exSounds, " ");

    // adds initial cons and all cons into one list
    const initialCMess = [...iConsList, ...allConsList];
    const finalCMess = [...fConsList, ...allConsList];

    // cleans the lists of empty values
    const initialCList = initialCMess.filter(Boolean);
    const finalCList = finalCMess.filter(Boolean);

    // make sound lists
    const sepSounds = [iConsList, vowelsList, fConsList, tonesList, sylBreak, allConsList]
    const allSounds = [initialCList, vowelsList, finalCList, tonesList, sylBreak];
    const exceptList = exList

    // make final rulelist
    const ruleList = [wordRules, sylRules, sepSounds, exceptList, allSounds];
    // send info to all other places
    SendInfo(ruleList);

    return ruleList;
}
function GetFile() {
    // console.log("GetFile()");
    // get defaults value
    let file = '';
    const defaults = document.getElementById('defaults');
    // console.log(defaults);
    // console.log(defaults.value);

    // imported copypaste info
    if (defaults.value === "none") {
        file = document.getElementById("full-file-text").value;
    } else if (defaults.value === "mer") {
        // merlang default
        file = "1,3,2,25|0,1,1,1,0,1,0,1,.|cc,dd,kk,tt,pp,qq,c',d',k',t',p',q',g',ts,ll,rr,s'|a,i,u,w,h,m,n,aa,ii,uu,ww,hh,mm,nn||^,-,_,^-,^_,-_,-^,_^,_-|c,d,k,t,p,q,g,ch,l,ss,sss,s|wh,wm,wn,hw,mw,nw,h^,h-,h_,n^,n-,n_,m^,m-,m_,ii.i,aa.a,uu.u,hh.h,nn.n,mm.m,i.ii,a.aa,u.uu,w.ww,ww.w,h.hh,n.nn,m.mm";
    } else if (defaults.value === "zih") {
        // zihdehrroh default
        file = "1,4,2,25|0,1,1,1,0,1,0,1,-||ai,ee,ie,oh,oo,uh,a,eh,ih,o',oi,uh|||r,f,j,h,l,m,n,p,s,w,th,sh,v,rr,y,jh,g,db,t,k,z,ch,thh|";
    } else if (defaults.value === "jap") {
        // japanese default
        file = "1,10,2,25|0,1,1,1,0,1,0,1,|k,sh,t,ch,r,ts,h,m,y,w|a,i,u,e,o|||s,n|shu,cho,ti,tu,yi,ye,we,wu,we,sha,she,tsi,tsa,tse,tso";
    } else if (defaults.value === "base") {
        // base ta' default
        file = "1,4,2,25|0,2,1,2,0,2,0,1,||a||'|t|u,ttaa'tt";
    } else if (defaults.value === "sim") {
        // simple default
        file = "1,4,1,25|0,1,1,1,0,1,0,1,-|b,c|a,e,o|l,m|',_|t,d|ba,em";
    }
    // console.log(`GetFile defaults.value: ${defaults.value}`);
    // console.log(`GetFile file: ${file}`);

    const sectionedFile = ParseList(file, "|");
    const word = sectionedFile[0]; //word rules
    const syl = sectionedFile[1]; //syl rules + sylbreak
    const icon = sectionedFile[2]; //ic
    const vowel = sectionedFile[3]; //v
    const fcon = sectionedFile[4]; //fc
    const tone = sectionedFile[5]; //t
    const con = sectionedFile[6]; //c
    const ex = sectionedFile[7]; //excludelist

    // parse lists
    const words = ParseList(word, ",");
    const syls = ParseList(syl, ",");
    const ic = ParseList(icon, ",");
    const v = ParseList(vowel, ",");
    const fc = ParseList(fcon, ",");
    const t = ParseList(tone, ",");
    const c = ParseList(con, ",");
    const exceptList = ParseList(ex, ",");

    const sylBreak = syls[8];
    // console.log(`sylBreak in getFile: ${sylBreak}`);

    // prepare for all sounds dict
    const iCons = [...ic, ...c];
    const fCons = [...fc, ...c];

    const wordRules = [[parseInt(words[0]), parseInt(words[1])], [parseInt(words[2]), parseInt(words[3])]]
    const sylRules = [[parseInt(syls[0]), parseInt(syls[1])], [parseInt(syls[2]), parseInt(syls[3])], [parseInt(syls[4]), parseInt(syls[5])], [parseInt(syls[6]), parseInt(syls[7])], sylBreak]
    const sepSounds = [ic, v, fc, t, sylBreak, c];
    const allSounds = [iCons, v, fCons, t, sylBreak];

    const ruleList = [wordRules, sylRules, sepSounds, exceptList, allSounds];
    // console.log(ruleList);
    return ruleList;
}
function SendInfo(ruleList) {
    // get all info from ruleList
    const wordRules = ruleList[0];
    const sylRules = ruleList[1];
    const sepSounds = ruleList[2];
    const exList = ruleList[3];
    const allSounds = ruleList[4];

    const ic = sepSounds[0];
    const v = sepSounds[1];
    const fc = sepSounds[2];
    const t = sepSounds[3];
    const sb = sepSounds[4];
    const c = sepSounds[5];

    // send it to the file place
    const fileOutput = `${wordRules}|${sylRules}|${ic}|${v}|${fc}|${t}|${c}|${exList}`;
    fileInfo.value = fileOutput;

    // send it to the settings
    // word rules
    document.getElementById("word-syl-min").value = wordRules[0][0];
    document.getElementById("word-syl-max").value = wordRules[0][1];
    document.getElementById("word-letter-min").value = wordRules[1][0];
    document.getElementById("word-letter-max").value = wordRules[1][1];
    // syl rules
    document.getElementById("ic-syl-min").value = sylRules[0][0];
    document.getElementById("ic-syl-max").value = sylRules[0][1];
    document.getElementById("v-syl-min").value = sylRules[1][0];
    document.getElementById("v-syl-max").value = sylRules[1][1];
    document.getElementById("fc-syl-min").value = sylRules[2][0];
    document.getElementById("fc-syl-max").value = sylRules[2][1];
    document.getElementById("t-syl-min").value = sylRules[3][0];
    document.getElementById("t-syl-max").value = sylRules[3][1];
    // syl break
    document.getElementById("syl-break").value = sb;

    // console.log(sepSounds);
    // sounds
    document.getElementById("c-sounds").value = GenStringFromList(c, " ");
    document.getElementById("ic-sounds").value = GenStringFromList(ic, " ");
    document.getElementById("v-sounds").value = GenStringFromList(v, " ");
    document.getElementById("fc-sounds").value = GenStringFromList(fc, " ");
    document.getElementById("t-sounds").value = GenStringFromList(t, " ");
    document.getElementById("ex-sounds").value = GenStringFromList(exList, " ");
}
// change defaults and fileInfo
allDefaults.addEventListener("change", LoadDefaultInfo);
fileInfo.addEventListener("input", checkIfModified);
let currentDefault = "";
function LoadDefaultInfo() {
    // figure out what the default chosen is
    const theDefault = allDefaults.value;

    currentDefault = ""
    if (theDefault === "mer") {
        // merlang default
        currentDefault = "1,3,2,25|0,1,1,1,0,1,0,1,.|cc,dd,kk,tt,pp,qq,c',d',k',t',p',q',g',ts,ll,rr,s'|a,i,u,w,h,m,n,aa,ii,uu,ww,hh,mm,nn||^,-,_,^-,^_,-_,-^,_^,_-|c,d,k,t,p,q,g,ch,l,ss,sss,s|wh,wm,wn,hw,mw,nw,h^,h-,h_,n^,n-,n_,m^,m-,m_,ii.i,aa.a,uu.u,hh.h,nn.n,mm.m,i.ii,a.aa,u.uu,w.ww,ww.w,h.hh,n.nn,m.mm";

    } else if (theDefault === "zih") {
        // zihdehrroh default
        currentDefault = "1,4,2,25|0,1,1,1,0,1,0,1,-||ai,ee,ie,oh,oo,uh,a,eh,ih,o',oi,uh|||r,f,j,h,l,m,n,p,s,w,th,sh,v,rr,y,jh,g,db,t,k,z,ch,thh|";

    } else if (theDefault === "jap") {
        // japanese default
        currentDefault = "1,10,2,25|0,1,1,1,0,1,0,1,|k,sh,t,ch,r,ts,h,m,y,w|a,i,u,e,o|||s,n|shu,cho,ti,tu,yi,ye,we,wu,we,sha,she,tsi,tsa,tse,tso";

    } else if (theDefault === "base") {
        // base ta' default
        currentDefault = "1,4,2,25|0,2,1,2,0,2,0,1,||a||'|t|u,ttaa'tt";

    } else if (theDefault === "sim") {
        // simple default
        currentDefault = "1,4,1,25|0,1,1,1,0,1,0,1,-|b,c|a,e,o|l,m|',_|t,d|ba,em";
    }

    // if it is a default
    // add the default rules to the file
    if (theDefault !== "none") {
        const fileOutput = `${currentDefault}`;
        fileInfo.value = fileOutput;
    }

    const ruleList = GetFile()
    SendInfo(ruleList);
}
function checkIfModified() {
    if (allDefaults.value !== "none" && fileInfo.value !== currentDefault) {
        allDefaults.value = "none";
    }
    const ruleList = GetFile()
    SendInfo(ruleList);
}

// generate the words
function CreateWord(ruleList) {
    // console.log("CreateWord");
    // console.log(ruleList);
    // get info
    const wordRules = ruleList[0];
    const sylRules = ruleList[1];
    const sounds = ruleList[4];

    const wordSylRules = wordRules[0];
    const minSyl = parseInt(wordSylRules[0]);
    const maxSyl = parseInt(wordSylRules[1]);

    const icRules = sylRules[0];
    const vRules = sylRules[1];
    const fcRules = sylRules[2];
    const tRules = sylRules[3];
    const sylBreak = sylRules[4];

    // console.log(`Sounds:`);
    // console.log(sounds);
    // console.log(`sylBreak: ${sylBreak}`);

    let word = ''
    const sbLen = sylBreak.length;

    // get length of word => wordLen
    const len_list = GenLenFromNum(minSyl, maxSyl)
    const wordLen = getRandomChoice(len_list)

    // for the length of the word in syllables
    for (let i = 0; i < wordLen; i++) {
        // get the length of syllable info
        const icLen = getRandomChoice(GenLenFromNum(icRules[0], icRules[1]));
        const vLen = getRandomChoice(GenLenFromNum(vRules[0], vRules[1]));
        const fcLen = getRandomChoice(GenLenFromNum(fcRules[0], fcRules[1]));
        const tLen = getRandomChoice(GenLenFromNum(tRules[0], tRules[1]));

        // generate the syllable
        // if it comes out undefined, then it really is just empty
        let syl = ""
        let iSound = GenSound(sounds[0], icLen);
        if (iSound == "undefined") { iSound = "" };
        let vSound = GenSound(sounds[1], vLen);
        if (vSound == "undefined") { vSound = "" };
        let fSound = GenSound(sounds[2], fcLen);
        if (fSound == "undefined") { fSound = "" };
        let tSound = GenSound(sounds[3], tLen);
        if (tSound == "undefined") { tSound = "" };

        syl = iSound + vSound + tSound + fSound + sylBreak;
        // add the syllable to the end of the word (with sylBreak)
        word += syl;
        // console.log(`CreateWord syl: ${syl}`);
        // console.log(`CreateWord word: ${word}`);
    }
    let theWord = word;
    // if the sylbreak is not blank,
    if (sbLen != 0) {
        // take the sylbreak off the end of the word
        theWord = word.slice(0, -sbLen);
        // console.log("CreateWord: sbl taken off");
    }
    // console.log(`CreateWord theWord: ${theWord}`); //broken
    return theWord;
}
function TestWord(ruleList) {
    // console.log("TestWord");
    // get info
    const exList = ruleList[3];
    const wordRules = ruleList[0];
    const wordLength = wordRules[1];
    const MinLength = wordLength[0];
    // console.log(MinLength);
    const MaxLength = wordLength[1];
    // console.log(MaxLength);

    let badList = [];
    let word = ''

    // make a do while or a for loop with test to see if the word works
    let badWord = false
    breakcounter = 0;
    do {
        badWord = false
        // make the word
        word = CreateWord(ruleList);
        // test if word is too long
        if (word.length > MaxLength) {
            console.log(`${word} too long`);
            badList.push(word);
            badWord = true;
        } else if (word.length < MinLength) {
            console.log(`${word} too short`);
            badList.push(word);
            badWord = true;
        }
        // test if word is in except list
        if (exList[0].length > 0) {
            // ^ is so if the list is empty, 
            // it doesn't spit out all words as excluded
            // console.log(exList);

            for (const sound of exList) {
                if (word.includes(sound)) {
                    console.log(`${word} has excluded sound(s)`);
                    badList.push(word);
                    badWord = true;
                }

            }
        }
        breakcounter++;
        if (breakcounter > 10000) {
            console.log("break")
            word = "Error Word (tried 10 000 times)"
            break;
        }
    } while (badWord == true);
    // the tested is the length in letters, and use of excluded words

    // console.log(`${word} accepted`);
    return word;
}
// generate sounds and lengths
function GenLenFromNum(min, max) {
    // console.log("GenLenFromNum");
    // make a list that gets number from smallest to largest
    let lenList = [];
    if ((max - min) == 0) {
        lenList.push(min);
    } else {
        for (let i = min; i < max + 1; i++) {
            lenList.push(i)
        }
    }
    return lenList;
}
function GenSound(list, num) {
    // console.log("GenSound");
    let sounds = ''
    // for the length of num
    for (let i = 0; i < num; i++) {
        // choose sounds from list
        let sound = getRandomChoice(list);
        sounds += sound;
    }
    return sounds;
}
// helper functions
function getRandomChoice(arr) {
    // console.log("getRandomChoice");
    const randomIndex = Math.floor(Math.random() * arr.length);
    const value = arr[randomIndex];
    return value;
}
function ParseList(string, listBreak) {
    return string.split(listBreak)
}
function GenStringFromList(list, space) {
    let string = ""
    list.forEach(item => {
        if (item.length > 0) {
            string += item + space;
        }
    });
    return string;
}

// light/dark mode
const lightDarkButton = document.getElementById("light-dark");
let currentTheme = "dark"
lightDarkButton.addEventListener("click", ChangeTheme);
function ChangeTheme() {
    // console.log("light dark mode");
    // get elements
    const body = document.querySelector("body");
    const h1 = document.querySelectorAll("h1");
    const h2 = document.querySelectorAll("h2");
    const h3 = document.querySelectorAll("h3");
    const h4 = document.querySelectorAll("h4");
    const p = document.querySelectorAll("p");
    const b = document.querySelectorAll("b");
    const op = document.querySelectorAll(".optional");
    const sec = document.querySelectorAll(".section-box");
    const inp = document.querySelectorAll("input");
    const text = document.querySelector("textarea");
    const out = document.querySelectorAll(".output");
    const output = document.querySelectorAll(".output p");
    const lab = document.querySelectorAll("label");
    const drop = document.querySelector("select");
    const opt = document.querySelectorAll("option");
    const f = document.querySelector("footer");
    const moon = document.getElementById("white");
    const shadow = document.getElementById("black");

    // change the theme
    if (currentTheme === "dark") {
        currentTheme = "light";
        // console.log("change to light");
    } else if (currentTheme === "light") {
        currentTheme = "dark";
        // console.log("change to dark");
    }

    // if dark mode
    if (currentTheme === "dark") {
        body.style.background = "black";
        inp.forEach(i => { i.style.background = "black"; i.style.color = "white"});
        out.forEach(o => { o.style.background = "black"; o.style.color = "white"});
        output.forEach(o => { o.style.background = "black"; o.style.color = "white"});
        lab.forEach(l => { l.style.color = "white"});
        h1.forEach(h => { h.style.color = "white" });
        h2.forEach(h => { h.style.color = "white" });
        h3.forEach(h => { h.style.color = "white" });
        h4.forEach(h => { h.style.color = "white" });
        p.forEach(p => { p.style.color = "white" });
        b.forEach(p => { p.style.color = "white" });
        op.forEach(p => { p.style.color = "lightgray" });
        sec.forEach(s => { s.style.background = "#1e3333"});
        text.style.background = "black"; text.style.color = "white";
        drop.style.background = "black"; drop.style.color = "white"; 
        opt.forEach(o => {o.style.color = "white"});
        f.style.background = "darkslategrey";

        moon.style.background = "white";
        shadow.style.background = "black";
        // console.log("dark mode");
    }
    // if light mode
    else if (currentTheme === "light") {
        body.style.background = "white";
        inp.forEach(i => { i.style.background = "white"; i.style.color = "black"});
        out.forEach(o => { o.style.background = "white"; o.style.color = "black"});
        output.forEach(o => { o.style.background = "white"; o.style.color = "black"});
        h1.forEach(h => { h.style.color = "black" });
        h2.forEach(h => { h.style.color = "black" });
        h3.forEach(h => { h.style.color = "black" });
        h4.forEach(h => { h.style.color = "black" });
        p.forEach(p => { p.style.color = "black" });
        b.forEach(p => { p.style.color = "black" });
        lab.forEach(l => { l.style.color = "black"});
        op.forEach(p => { p.style.color = "#2b2b2b" });
        sec.forEach(s => { s.style.background = "paleturquoise"});
        text.style.background = "white"; text.style.color = "black";
        drop.style.background = "white"; drop.style.color = "black"; 
        opt.forEach(o => {o.style.color = "black"});
        f.style.background = "paleturquoise";
        
        moon.style.background = "black";
        shadow.style.background = "white";
        // console.log("light mode");
    }
}

// 1,4,1,25|0,1,1,1,0,1,0,1,-|b,c|a,e,o|l,m|',_|t,d|ba,em
// 1,4,2,25|0,1,1,1,0,1,0,1,|k,sh,t,ch,r,ts,h,m,y,w|a,i,u,e,o|||s,n|shu,cho,ti,tu,yi,ye,we,wu,we,sha,she,tsi,tsa,tse,tso
